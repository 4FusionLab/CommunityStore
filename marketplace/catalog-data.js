"use strict";

const browserCatalogData = (() => {
  const base = new URL("../catalog/", document.currentScript.src);
  const targets = new Set(["windows-x64", "mac-arm64", "mac-x64"]);
  const manifestLanguages = {en: "1033", ru: "1049", fr: "1036", de: "1031", "pt-BR": "1046", "zh-Hans": "2052"};
  const snapshots = new Map();
  const requests = new Map();
  const readmes = new Map();
  const imageFields = ["icon", "shot0", "shot1", "shot2", "readmeShot0", "readmeShot1", "readmeShot2", "readmeShot3"];
  const ownerName = /^[a-z\d][a-z\d-]{0,38}$/i;
  const repoName = /^[a-z\d][a-z\d-]{0,38}\/(?!\.{1,2}$)[a-z\d_.-]+$/i;
  const imageName = /^[a-f\d]{64}\.(?:png|jpeg|webp)$/;
  const readmeName = /^README(?:\.(?:ru|fr|de|pt-BR|zh-Hans))?\.md$/;
  const textName = /^[a-f\d]{64}\.txt$/;
  const versionTag = /^v?\d+\.\d+(?:\.\d+(?:\.\d+)?)?(?:\+[\p{L}\p{N}_.-]+)?$/iu;
  const controlCharacters = /[\u0000-\u001f\u007f]/;
  let activeTarget;

  const string = (value) => typeof value === "string" ? value : "";
  const list = (value) => Array.isArray(value) ? value : [];
  const record = (value) => value !== null && typeof value === "object" && !Array.isArray(value);
  const count = (value) => Number.isSafeInteger(value) && value >= 0 ? value : 0;
  const lang = (value) => Object.hasOwn(manifestLanguages, value) ? value : "en";

  async function fetchText(url, limit, cache = "default") {
    const response = await fetch(url, {cache, mode: "same-origin", redirect: "error", signal: AbortSignal.timeout(20000)});
    if (!response.ok || Number(response.headers.get("content-length")) > limit) {
      throw new Error("Unable to read catalog data");
    }
    const decoder = new TextDecoder();
    const reader = response.body.getReader();
    let bytes = 0;
    let text = "";
    while (true) {
      const {done, value} = await reader.read();
      if (done) return text + decoder.decode();
      bytes += value.byteLength;
      if (bytes > limit) {
        await reader.cancel();
        throw new Error("Catalog data exceeds its size limit");
      }
      text += decoder.decode(value, {stream: true});
    }
  }

  function parseSnapshot(document) {
    if (document?.schemaVersion !== 1 || !record(document.owners)) {
      throw new Error("Invalid catalog schema");
    }
    const entries = new Map();
    const owners = Object.keys(document.owners);
    for (const [owner, rows] of Object.entries(document.owners)) {
      if (!ownerName.test(owner) || !Array.isArray(rows)) throw new Error("Invalid catalog owner");
      for (const {source, release} of rows) {
        const repo = string(source?.repo);
        const tag = string(release?.tag);
        if (!repoName.test(repo) || repo.split("/")[0].toLowerCase() !== owner.toLowerCase() ||
            !string(source.name) || !tag || controlCharacters.test(tag) || tag === "." || tag === ".." ||
            !record(release.identity) || !Array.isArray(release.history)) {
          throw new Error("Invalid catalog entry");
        }
        entries.set(repo.toLowerCase(), {source, release});
      }
    }
    return {owners, entries};
  }

  function description(source, identity, language) {
    if (string(source.description).trim()) return source.description.trim();
    const values = record(identity.manifestDescriptions) ? identity.manifestDescriptions : {};
    for (const key of [language.toLowerCase(), manifestLanguages[language], language.split("-")[0],
      "", "en", "1033", ...Object.keys(values)]) {
      const text = string(values[key]).trim();
      if (text) return text;
    }
    return "";
  }

  function releaseAsset(asset, repo, tag) {
    const name = string(asset?.name);
    const url = string(asset?.browser_download_url);
    if (!/\.zip$/i.test(name) || /[/\\]/.test(name) || controlCharacters.test(name) ||
        !url.startsWith("https://github.com/") || /[\s\\?#]/.test(url)) return null;
    try {
      const link = new URL(url);
      const prefix = `/${repo}/releases/download/`;
      const path = link.pathname.slice(prefix.length);
      const separator = path.lastIndexOf("/");
      if (link.search || link.hash || !link.pathname.toLowerCase().startsWith(prefix.toLowerCase()) ||
          separator < 0 || decodeURIComponent(path.slice(0, separator)) !== tag ||
          decodeURIComponent(path.slice(separator + 1)) !== name) return null;
      const digest = string(asset.digest);
      const compatible = asset.compatible === true && /^sha256:[a-f\d]{64}$/.test(digest);
      return {name, url: link.href, browser_download_url: link.href, digest, compatible};
    } catch {
      return null;
    }
  }

  function marketplaceRow(source, release, language) {
    const {repo, name} = source;
    const {identity, tag} = release;
    const assets = list(release.assets).map((asset) => releaseAsset(asset, repo, tag)).filter(Boolean);
    const available = !release.draft && !release.prerelease && !release.error && versionTag.test(tag.trim()) &&
      repo.toLowerCase() !== "4fusionlab/communitystore" && assets.some((asset) => asset.compatible);
    return {
      repo, name, tag, assets, available, author: string(identity.author),
      description: description(source, identity, language),
      topics: list(source.topics).filter((topic) => typeof topic === "string"),
      notes: string(release.notes).slice(0, 16000),
      stars: count(release.stars),
      totalDownloads: count(release.totalDownloads),
      publishedAt: string(release.publishedAt),
      prerelease: release.prerelease === true,
      artworkRevision: string(release.artworkRevision),
      matches: [],
      updates: [],
    };
  }

  async function load(target, language, {refresh = false} = {}) {
    if (!targets.has(target)) throw new Error("Unknown catalog platform");
    if (!requests.has(target) && (refresh || !snapshots.has(target))) {
      const url = new URL(`v1-${target}.json`, base);
      requests.set(target, fetchText(url, 32 * 1024 * 1024, "no-cache")
        .then((text) => parseSnapshot(JSON.parse(text)))
        .then((snapshot) => {
          snapshots.set(target, snapshot);
          return snapshot;
        })
        .finally(() => requests.delete(target)));
    }
    const snapshot = await (requests.get(target) ?? snapshots.get(target));
    activeTarget = target;
    return {
      catalog: [...snapshot.entries.values()].filter(({release}) => release.isAddin === true)
        .map(({source, release}) => marketplaceRow(source, release, lang(language))),
      owners: snapshot.owners.slice(),
      ownerAvatars: {},
    };
  }

  function downloads(release) {
    return release.history.filter((item) => item && !item.draft && string(item.tag)).map((item) => ({
      tag: item.tag,
      date: string(item.publishedAt),
      prerelease: item.prerelease === true,
      files: list(item.attachments).filter((asset) => string(asset?.name))
        .map((asset) => [asset.name, count(asset.download_count)]),
    }));
  }

  function readmeText(file) {
    if (!readmes.has(file)) {
      if (readmes.size >= 24) readmes.delete(readmes.keys().next().value);
      readmes.set(file, fetchText(new URL("artwork/" + file, base), 96 * 1024).catch(() => {
        readmes.delete(file);
        return "";
      }));
    }
    return readmes.get(file);
  }

  async function artwork({repo, key, tag, kind, language, target = activeTarget}) {
    const release = snapshots.get(target)?.entries.get(string(repo ?? key).toLowerCase())?.release;
    if (!release || (tag && release.tag !== tag)) return {};
    if (kind === "downloads") return {downloads: downloads(release)};
    if (kind !== "card" && kind !== "detail") return {};
    const indexed = release.artwork;
    const fields = indexed?.[lang(language)] ?? indexed?.en ?? {};
    const data = {};
    for (const field of kind === "card" ? imageFields.slice(0, 2) : imageFields) {
      const thumbnail = string(fields.thumbnail);
      const filename = kind === "card" && field === "shot0" && imageName.test(thumbnail) ? thumbnail : fields[field];
      if (imageName.test(string(filename))) data[field] = new URL("artwork/" + filename, base).href;
    }
    if (kind === "card") return data;

    const paths = Object.create(null);
    if (record(fields.readmePaths)) {
      for (const [path, field] of Object.entries(fields.readmePaths)) {
        if (imageFields.includes(field) && data[field] && !/[:\\]/.test(path) && !controlCharacters.test(path) &&
            path.split("/").every((part) => part && part !== "." && part !== "..")) paths[path] = field;
      }
    }
    data.readmePaths = paths;
    const readme = string(fields.readme);
    const file = string(fields.text);
    const about = readmeName.test(readme) && textName.test(file) ? await readmeText(file) : "";
    if (!about) return {...data, readmeUnavailable: true};
    return {...data, readme, about};
  }

  return {load, artwork};
})();

window.browserCatalogData = browserCatalogData;
