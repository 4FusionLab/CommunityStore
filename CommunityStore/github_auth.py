"""GitHub device authorization for the public catalog."""
import json
import re
import time
from dataclasses import asdict, dataclass
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .localization import Message

DEVICE_PAGE = "https://github.com/login/device"
CLIENT_ID = re.compile(r"[A-Za-z0-9_]{1,128}")
TOKEN = re.compile(r"[A-Za-z0-9_]{1,256}")


class AuthorizationError(Exception):
    pass


class RefreshRejected(AuthorizationError):
    """GitHub requires a new device authorization."""


@dataclass(frozen=True, repr=False)
class Tokens:
    access: str
    refresh: str = ""
    expires_at: int = 0
    refresh_expires_at: int = 0

    def encode(self):
        return json.dumps(asdict(self), separators=(",", ":")) if self.refresh else self.access

    @classmethod
    def decode(cls, value):
        if TOKEN.fullmatch(value):
            return cls(value)  # Earlier versions stored just the access token.
        try:
            pair = cls(**json.loads(value))
            if (TOKEN.fullmatch(pair.access) and TOKEN.fullmatch(pair.refresh)
                    and all(type(t) is int and t > 0 for t in (pair.expires_at, pair.refresh_expires_at))):
                return pair
        except (ValueError, TypeError):
            pass
        raise ValueError("Invalid stored GitHub credentials")

    @classmethod
    def from_response(cls, data):
        if data.get("scope") not in ("", "offline_access") or str(data.get("token_type")).lower() != "bearer":
            raise AuthorizationError(Message("github.scope_invalid"))
        access = data.get("access_token")
        if not isinstance(access, str) or not TOKEN.fullmatch(access):
            raise AuthorizationError(Message("github.failed"))
        if not any(key in data for key in ("refresh_token", "expires_in", "refresh_token_expires_in")):
            return cls(access)
        refresh = data.get("refresh_token")
        access_ttl, refresh_ttl = data.get("expires_in"), data.get("refresh_token_expires_in")
        if (not isinstance(refresh, str) or not TOKEN.fullmatch(refresh)
                or any(type(ttl) is not int or ttl <= 0 for ttl in (access_ttl, refresh_ttl))):
            raise AuthorizationError(Message("github.failed"))
        now = int(time.time())
        return cls(access, refresh, now + access_ttl, now + refresh_ttl)


def refresh_tokens(client_id, tokens):
    if not tokens.refresh or tokens.refresh_expires_at <= time.time():
        raise RefreshRejected
    try:
        data = _post("oauth/access_token", client_id=client_id, grant_type="refresh_token",
                     refresh_token=tokens.refresh)
        if data.get("error") in ("bad_refresh_token", "invalid_grant"):
            raise RefreshRejected
        renewed = Tokens.from_response(data)
        if not renewed.refresh:
            raise AuthorizationError(Message("github.failed"))
        return renewed
    except (HTTPException, OSError, ValueError):
        raise AuthorizationError(Message("github.request_failed")) from None


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _post(path, **fields):
    request = Request(f"https://github.com/login/{path}", data=urlencode(fields).encode("ascii"),
                      headers={"Accept": "application/json", "User-Agent": "Fusion-Community-Store"})
    try:
        response = build_opener(NoRedirect()).open(request, timeout=12)
    except HTTPError as error:
        if error.code != 400:
            error.close()
            raise
        # GitHub returns device_flow_disabled and other OAuth errors in JSON.
        response = error
    with response:
        data = json.loads(response.read(16 * 1024))
    if not isinstance(data, dict):
        raise AuthorizationError(Message("github.failed"))
    return data


def _fail(data):
    error = data.get("error")
    key = {
        "access_denied": "denied",
        "expired_token": "expired",
        "token_expired": "expired",
        "incorrect_client_credentials": "app_invalid",
        "device_flow_disabled": "app_invalid",
    }.get(error if isinstance(error, str) else "", "failed")
    raise AuthorizationError(Message(f"github.{key}"))


def authorize(client_id, cancelled, show_code):
    """Return the token to the caller, or None when the user cancels."""
    if not CLIENT_ID.fullmatch(client_id):
        raise AuthorizationError(Message("github.app_invalid"))
    if cancelled.is_set():
        return None
    try:
        return _authorize(client_id, cancelled, show_code)
    except (OSError, ValueError, HTTPException):
        # Never surface GitHub response bodies or transport details.
        raise AuthorizationError(Message("github.failed")) from None


def _authorize(client_id, cancelled, show_code):
    started = time.monotonic()
    device = _post("device/code", client_id=client_id, scope="offline_access")
    code, device_code = device.get("user_code"), device.get("device_code")
    interval, duration = device.get("interval"), device.get("expires_in")
    if not (isinstance(code, str) and re.fullmatch(r"[A-Z0-9]{4}-[A-Z0-9]{4}", code)
            and isinstance(device_code, str) and device_code
            and device.get("verification_uri") == DEVICE_PAGE
            and type(interval) is int and interval > 0 and type(duration) is int and duration > 0):
        _fail(device)
    if cancelled.is_set():
        return None
    expires = started + duration
    show_code(code)
    while (remaining := expires - time.monotonic()) > 0:
        if cancelled.wait(min(interval, remaining)):
            return None
        if time.monotonic() >= expires:
            break
        try:
            data = _post("oauth/access_token", client_id=client_id, device_code=device_code,
                         grant_type="urn:ietf:params:oauth:grant-type:device_code")
        except (URLError, TimeoutError) as error:
            # Back off after connection timeouts. HTTP errors without an OAuth
            # response end the attempt rather than driving repeated requests.
            if getattr(error, "code", None):
                raise
            interval *= 2
            continue
        if cancelled.is_set():
            return None
        if "access_token" in data:
            return Tokens.from_response(data)
        error = data.get("error")
        if error == "slow_down":
            updated = data.get("interval")
            interval = max(interval + 5, updated) if type(updated) is int else interval + 5
        elif error != "authorization_pending":
            _fail(data)
    raise AuthorizationError(Message("github.expired"))
