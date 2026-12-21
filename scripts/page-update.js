// Every course (and the catalogue) serves its own script and manifest side by side.
(() => {
  const script = document.currentScript;
  const { page, version, build } = script.dataset;
  const manifest = new URL("versions.json", script.src);
  if (!/^https?:$/.test(manifest.protocol)) return;

  // The update link bypasses a cached HTML document. Keep the normal share URL.
  const here = new URL(location.href);
  if (here.searchParams.has("page-update")) {
    here.searchParams.delete("page-update");
    history.replaceState(history.state, "", here);
  }

  let banner, dismissed, pending = false;
  let latest = Number(build);

  function showUpdate(next) {
    if (banner?.dataset.version === next) return;
    banner?.remove();
    banner = null;
    if (next === version || next === dismissed) return;

    const box = document.createElement("aside");
    box.className = "page-update";
    box.dataset.version = next;
    box.setAttribute("aria-label", "Sideoppdatering");
    const message = document.createElement("div");
    message.setAttribute("role", "status");
    const update = document.createElement("button");
    update.type = "button";
    update.textContent = "Oppdater nå";
    update.onclick = () => {
      // A Bootstrap tab click can leave the previous tab's fragment in the URL.
      // Keep deeper anchors in the active pane, including exercise links.
      const url = new URL(location.href);
      const tab = document.querySelector("main .tab-pane.active > .ctm-tab-target[id]");
      const linkedPane = document.getElementById(url.hash.slice(1))?.closest(".tab-pane");
      if (tab && (!url.hash || (linkedPane && !linkedPane.classList.contains("active")))) {
        url.hash = tab.id;
      }
      url.searchParams.set("page-update", next);
      location.replace(url);
    };
    const later = document.createElement("button");
    later.type = "button";
    later.textContent = "Senere";
    later.onclick = () => {
      dismissed = next;
      box.remove();
      banner = null;
    };
    box.append(message, update, later);
    document.body.append(box);
    message.textContent = "En ny versjon av denne siden er tilgjengelig.";
    banner = box;
  }

  async function check() {
    if (document.hidden || pending) return;
    pending = true;
    try {
      // Bypass the browser cache and limit reuse at the Pages edge to one minute.
      manifest.searchParams.set("t", Math.floor(Date.now() / 60000));
      const response = await fetch(manifest, { cache: "no-store", signal: AbortSignal.timeout(12000) });
      if (!response.ok) return;
      const data = await response.json();
      const next = data.pages?.[page];
      if (!Number.isSafeInteger(data.build) || data.build <= latest ||
          typeof next !== "string" || !/^[0-9a-f]{16}$/.test(next)) return;
      latest = data.build;
      showUpdate(next);
    } catch {
      // Offline, interrupted navigation or a partial deployment. Try again later.
    } finally {
      pending = false;
    }
  }

  check();
  document.addEventListener("visibilitychange", check);
  window.addEventListener("pageshow", event => { if (event.persisted) check(); });
  window.addEventListener("online", check);
  setInterval(check, 5 * 60 * 1000);
})();
