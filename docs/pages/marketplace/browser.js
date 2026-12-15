"use strict";

window.communityStoreBrowser = (() => {
  const repository = "https://github.com/4FusionLab/CommunityStore";
  const languages = new Map([
    ["en", "en"], ["ru", "ru"], ["fr", "fr"], ["de", "de"], ["pt", "pt-BR"], ["zh", "zh-Hans"],
  ]);
  const targets = new Map([
    ["windows-x64", "Windows (x64)"],
    ["mac-arm64", "macOS (Apple silicon)"],
    ["mac-x64", "macOS (Intel)"],
  ]);
  const artworkRoot = new URL("../catalog/artwork/", document.baseURI).href;
  const settingsKey = "community-store:marketplace";
  const parameters = new URL(location.href).searchParams;
  const systemLanguage = languages.get(navigator.language?.toLowerCase().split("-")[0]) || "en";
  let preferences = {};
  try {
    preferences = JSON.parse(localStorage.getItem(settingsKey)) || {};
  } catch {
    // Browsing still works with storage disabled.
  }
  const requestedLanguage = parameters.get("lang") || preferences.language;
  let languageSetting = [...languages.values(), "system"].includes(requestedLanguage) ? requestedLanguage : "system";
  const requestedTarget = parameters.get("platform") || preferences.target;
  let target = targets.has(requestedTarget) ? requestedTarget
    : /mac/i.test(navigator.userAgentData?.platform || navigator.platform) ? "mac-arm64" : "windows-x64";
  const hiddenOwners = Array.isArray(preferences.hiddenOwners) ? preferences.hiddenOwners : [];
  const sortOrders = ["stars-desc", "stars-asc", "downloads-desc", "release-asc", "release-desc", "name-asc", "name-desc"];
  const marketSort = sortOrders.includes(preferences.marketSort) ? preferences.marketSort : "stars-desc";
  const translations = new Map();
  let platformSelect;
  let loading = false;

  async function loadTranslations(language) {
    if (!translations.has(language)) {
      const response = await fetch("locales/" + language + ".json");
      if (!response.ok) throw new Error("Could not load the display language.");
      const catalog = await response.json();
      translations.set(language, Object.fromEntries(Object.entries(catalog)
        .filter(([key]) => key.startsWith("ui.")).map(([key, value]) => [key.slice(3), value])));
    }
    return translations.get(language);
  }

  function publish(changes) {
    return receiveState(JSON.stringify({...state, ...changes}));
  }

  function save() {
    try {
      localStorage.setItem(settingsKey, JSON.stringify({
        target, language: languageSetting, hiddenOwners: state.settings.hiddenOwners, marketSort: state.settings.marketSort,
      }));
    } catch {
      // The current selection also remains available in this tab.
    }
  }

  function changeURL(repo, push = false) {
    const url = new URL(location.href);
    url.searchParams.set("lang", languageSetting);
    url.searchParams.set("platform", target);
    if (repo) url.searchParams.set("addin", repo);
    else url.searchParams.delete("addin");
    if (push) history.pushState({marketplaceEntry: true}, "", url);
    else history.replaceState(history.state, "", url);
  }

  function updateEntry() {
    const repo = new URL(location.href).searchParams.get("addin");
    if (state.catalog.some((row) => row.repo === repo)) {
      if (detail?.key !== repo) openDetails("catalog", repo);
    } else closeDetails();
  }

  async function load(nextTarget, nextLanguage, refresh = false) {
    if (loading) return false;
    loading = platformSelect.disabled = find("language").disabled = true;
    publish({checking: true, notice: ""});
    try {
      const language = nextLanguage === "system" ? systemLanguage : nextLanguage;
      const [dictionary, data] = await Promise.all([
        loadTranslations(language),
        browserCatalogData.load(nextTarget, language, {refresh}),
      ]);
      if (!publish({
        catalog: data.catalog, ownerAvatars: data.ownerAvatars, language, translations: dictionary,
        settings: {...state.settings, owners: data.owners, trustedOwners: data.owners, language: nextLanguage},
        checking: false, checked: Date.now() / 1000,
      })) return false;
      target = nextTarget;
      languageSetting = nextLanguage;
      find("browser-home").href = language === "ru" ? "../ru/" : "../";
      updateEntry();
      changeURL(detail?.key);
      save();
      return true;
    } catch (error) {
      console.error("Could not load the Community Store catalog.", error);
      publish({checking: false, notice: t("browser_catalog_error")});
      return false;
    } finally {
      loading = platformSelect.disabled = find("language").disabled = false;
      platformSelect.value = target;
      find("language").value = languageSetting;
    }
  }

  function setup() {
    document.body.dataset.browserStore = "";
    find("tabs").hidden = true;
    find("source-help").hidden = true;
    find("add-owner").hidden = true;
    find("default-sources").open = true;
    const strip = node("div", "browser-header");
    const brand = node("a", "browser-brand", "Community Store");
    brand.id = "browser-home";
    brand.href = "../";
    const logo = node("img");
    logo.src = "assets/open-catalog.png";
    logo.alt = "";
    brand.prepend(logo);
    const controls = node("div", "browser-controls");
    const language = find("language").parentElement;
    language.className = "browser-field";
    const platform = node("label", "browser-field");
    const label = node("span");
    label.dataset.i18n = "browser_platform";
    platformSelect = node("select");
    for (const [value, name] of targets) {
      const option = node("option", "", name);
      option.value = value;
      platformSelect.append(option);
    }
    platformSelect.value = target;
    platformSelect.addEventListener("change", () => load(platformSelect.value, languageSetting));
    platform.append(label, platformSelect);
    controls.append(platform, language);
    strip.append(brand, controls);
    find("tabs").before(strip);
  }

  async function start() {
    const language = languageSetting === "system" ? systemLanguage : languageSetting;
    try {
      const dictionary = await loadTranslations(language);
      setup();
      if (!publish({
        language, translations: dictionary, installed: [], catalog: [], github: {}, batchResults: [],
        ownerCounts: {}, discoveryErrors: {}, checked: 0, checking: true,
        settings: {guideSeen: true, owners: [], trustedOwners: [], language: languageSetting, hiddenOwners, marketSort},
      })) return;
      find("browser-home").href = language === "ru" ? "../ru/" : "../";
      window.addEventListener("popstate", () => {
        updateEntry();
        changeURL(detail?.key);
      });
      await load(target, languageSetting);
    } catch (error) {
      console.error("Could not start Community Store Marketplace.", error);
      startup.textContent = "Could not load Community Store.";
    }
  }

  function report({kind, repo, owner}) {
    const russian = state.language === "ru";
    if (kind === "security") {
      location.assign(repository + (russian ? "/blob/main/SECURITY.ru.md" : "/blob/main/SECURITY.md"));
      return true;
    }
    const query = new URLSearchParams({template: `report-${kind}${russian ? "-ru" : ""}.yml`});
    if (kind === "source" && state.settings.owners.includes(owner)) query.set("github-owner", owner);
    const entry = kind === "addin" && state.catalog.find((row) => row.repo === repo);
    if (entry) {
      query.set("repository", entry.repo);
      if (encodeURIComponent(entry.tag).length <= 1350) query.set("release-tag", entry.tag);
    }
    location.assign(repository + "/issues/new?" + query);
    return true;
  }

  async function request(name, data) {
    switch (name) {
      case "check":
        return load(target, languageSetting, true);
      case "language":
        return load(target, data.language);
      case "setMarketSort":
        if (!sortOrders.includes(data.order)) return false;
        publish({settings: {...state.settings, marketSort: data.order}});
        save();
        return true;
      case "setOwnerHidden": {
        const owner = data.url.toLowerCase();
        const hidden = new Set(state.settings.hiddenOwners);
        if (data.hidden) hidden.add(owner);
        else hidden.delete(owner);
        publish({settings: {...state.settings, hiddenOwners: [...hidden]}});
        save();
        return true;
      }
      case "download": {
        const entry = state.catalog.find((row) => row.repo === data.repo);
        const asset = entry?.available && entry.assets.find((item) => item.name === data.asset && item.compatible);
        if (!asset?.url) return false;
        location.assign(asset.url);
        return true;
      }
      case "report":
        return report(data);
      default:
        return false;
    }
  }

  return {
    start, request,
    artwork: (data) => browserCatalogData.artwork({...data, target, language: state.language}),
    isArtworkURL: (url) => url.startsWith(artworkRoot) && /^[a-f0-9]{64}\.(?:png|jpeg|webp)$/.test(url.slice(artworkRoot.length)),
    openEntry: (repo) => changeURL(repo, true),
    closeEntry: () => {
      if (history.state?.marketplaceEntry) history.back();
      else {
        closeDetails();
        changeURL("");
      }
    },
  };
})();
