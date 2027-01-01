"use strict";
const STORES = [["crealitycloud","Creality Cloud"],["makerworld","MakerWorld"],["printables","Printables"],["cults3d","Cults3D"],["thingiverse","Thingiverse"],["thangs","Thangs"],["myminifactory","MyMiniFactory"]];
const $ = id => document.getElementById(id);
const grid = $("grid"), filters = $("filters"), dlg = $("viewer"), q = $("q"), onlyPreview = $("only-preview");
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
let models = [], cat = "All", lastFocus = null;

const isHttps = u => typeof u === "string" && /^https:\/\/[^\s]+$/.test(u);
const listings = m => STORES.filter(([k]) => isHttps(m.listings && m.listings[k]));
const mcListings = m => STORES.filter(([k]) => isHttps(m.multicolor && m.multicolor.listings && m.multicolor.listings[k]));
const availability = m => listings(m).length ? "buy" : (m.preview ? "preview" : "research");
const LABEL = { buy: "Available to print", preview: "3D preview · not yet for sale", research: "Design study · In research" };

function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") e.className = v; else if (k === "text") e.textContent = v; else e.setAttribute(k, v === true ? "" : v);
  }
  for (const k of kids) if (k != null) e.append(k);
  return e;
}

fetch("data/models.json", { cache: "no-store" }).then(r => r.json()).then(d => {
  models = d;
  drawFilters(); draw(); openFromHash();
}).catch(() => { grid.replaceChildren(el("p", { class: "empty", text: "The catalogue could not be loaded." })); });

function drawFilters() {
  const cats = ["All", ...new Set(models.map(m => m.category))];
  filters.replaceChildren(...cats.map(c => {
    const b = el("button", { type: "button", "aria-pressed": String(c === cat), text: c });
    b.onclick = () => { cat = c; drawFilters(); draw(); };
    return b;
  }));
}

function matches(m, term) {
  if (!term) return true;
  const hay = [m.name, m.name_ar, m.location, m.category, m.summary, m.date].filter(Boolean).join(" ").toLowerCase();
  return term.toLowerCase().split(/\s+/).every(t => hay.includes(t));
}

function draw() {
  const term = q.value.trim();
  const list = models.filter(m => (cat === "All" || m.category === cat) && matches(m, term) && (!onlyPreview.checked || m.preview));
  $("count").textContent = list.length + (list.length === 1 ? " model" : " models") + (term ? " for “" + term + "”" : "");
  if (!list.length) { grid.replaceChildren(el("p", { class: "empty", text: "No models match. Try another search." })); return; }
  grid.replaceChildren(...list.map(m => {
    const a = availability(m);
    const thumb = el("div", { class: "thumb", "aria-hidden": "true" }, m.poster ? el("img", { src: m.poster, alt: "", loading: "lazy", width: 640, height: 480 }) : "۞");
    const card = el("button", { type: "button", class: "card", "aria-label": m.name + ", " + LABEL[a] },
      thumb,
      el("div", { class: "info" },
        el("h3", { text: m.name }),
        el("div", { class: "meta", text: m.location || m.category }),
        el("span", { class: "badge " + a, text: LABEL[a] })));
    card.onclick = () => { lastFocus = card; location.hash = m.id; };
    return card;
  }));
}

function open(m) {
  $("v-cat").textContent = m.category;
  $("v-name").textContent = m.name;
  $("v-meta").textContent = [m.location, m.date].filter(Boolean).join(" · ");
  $("v-summary").textContent = m.summary || "";
  const a = availability(m);
  $("v-status").textContent = a === "buy" ? "Available on the marketplaces below." :
    a === "preview" ? (m.preview_note || "3D preview available. Printable files are being checked and are not for sale yet.") :
    m.preview_note || "Being researched. A 3D preview will appear here once a printable model passes checks.";
  $("v-fit").textContent = m.fit || "";
  $("v-guide").hidden = !(m.print_guide && m.print_guide.length);
  $("v-guide-list").replaceChildren(...(m.print_guide || []).map(t => el("li", { text: t })));
  const mv = $("mv"), none = $("no-model");
  if (m.preview) {
    mv.hidden = false; none.hidden = true;
    mv.setAttribute("alt", "Interactive 3D preview of " + m.name);
    if (m.poster) mv.setAttribute("poster", m.poster); else mv.removeAttribute("poster");
    mv.src = m.preview;
    if (reduceMotion) mv.removeAttribute("auto-rotate"); else mv.setAttribute("auto-rotate", "");
  } else {
    mv.removeAttribute("src");
    mv.hidden = true;
    none.hidden = false;
    none.replaceChildren(m.poster
      ? el("img", { src: m.poster, alt: "Design study for " + m.name })
      : el("p", { text: "No 3D preview yet." }));
  }
  current = m; mcColors = {}; originals = {};
  drawMulticolor(m); setTab("single", false);
  const ls = listings(m);
  $("v-buy").replaceChildren(...(ls.length ? ls.map(([k, n]) => el("a", { href: m.listings[k], target: "_blank", rel: "noopener", text: n + (((m.prices && m.prices[k]) || m.price) ? " · $" + ((m.prices && m.prices[k]) || m.price).toFixed(2) : "") })) :
    [el("p", { text: "Not listed on any marketplace yet." })]));
  const cr = m.credits || [];
  $("v-credits-wrap").hidden = !cr.length;
  $("v-credits").replaceChildren(...cr.map(c => el("li", {}, isHttps(c.url) ? el("a", { href: c.url, target: "_blank", rel: "noopener", text: c.title }) : c.title, " · " + [c.author, c.license, c.date].filter(Boolean).join(" · "))));
  if (!dlg.open) dlg.showModal();
  document.title = m.name + " · 3d.islam.museum";
}

// ---- editions: Single color / Multicolor tabs ----
let current = null, tab = "single", mcColors = {}, originals = {};
const SINGLE = [0.92, 0.89, 0.82, 1];
const tabs = { single: $("tab-single"), multi: $("tab-multi") }, panels = { single: $("panel-single"), multi: $("panel-multi") };
const toRgba = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).concat(1);
function setTab(t, focus) {
  tab = t;
  for (const k of ["single", "multi"]) {
    const on = k === t;
    tabs[k].setAttribute("aria-selected", String(on)); tabs[k].tabIndex = on ? 0 : -1; panels[k].hidden = !on;
  }
  if (focus) tabs[t].focus();
  applyColours();
}
for (const k of ["single", "multi"]) tabs[k].onclick = () => setTab(k, false);
$("tab-single").parentElement.addEventListener("keydown", e => {
  const order = ["single", "multi"], i = order.indexOf(tab);
  const next = e.key === "ArrowRight" ? order[(i + 1) % 2] : e.key === "ArrowLeft" ? order[(i + 1) % 2] : e.key === "Home" ? "single" : e.key === "End" ? "multi" : null;
  if (next) { e.preventDefault(); setTab(next, true); }
});
function applyColours() {
  const mv = $("mv"), mc = current && current.multicolor;
  if (!mv.model || !mc) return;
  const byMat = {}; for (const p of mc.parts) if (p.material) byMat[p.material] = p;
  for (const mat of mv.model.materials) {
    const pbr = mat.pbrMetallicRoughness;
    if (!(mat.name in originals)) originals[mat.name] = pbr.baseColorFactor.slice();
    const p = byMat[mat.name];
    pbr.setBaseColorFactor(tab === "single" ? SINGLE : (p && mc.geometry === "real") ? toRgba(mcColors[p.material] || p.color) : originals[mat.name]);
  }
}
$("mv").addEventListener("load", applyColours);
function drawMulticolor(m) {
  const mc = m.multicolor || { status: "in-preparation", geometry: "planned", parts: [] };
  const live = mcListings(m), real = mc.geometry === "real" && !!m.preview;
  $("mc-status").textContent = mc.status === "on-hold" ? "On hold: no multicolor edition is being produced yet (rights or text review pending)." :
    live.length ? "The bundle includes both editions. Assign filaments to the named parts in your slicer. Preview colors are for display only." :
    "Multicolor edition in preparation. The colours here are an interactive preview only, not a printable file. Verified multicolor print packs will be linked here when they are ready.";
  $("mc-geometry").textContent = real ? "These colours come from the model's real colour bodies (" + mc.parts.length + " bodies). Pick a colour to try filament combinations." :
    "Planned palette. This model's colour bodies are not modelled yet, so the 3D preview does not change colour.";
  $("mc-parts").replaceChildren(...mc.parts.map((p, n) => {
    const id = "mc-c-" + n;
    const pick = real && p.material ? el("input", { type: "color", id, value: p.color, "aria-label": "Preview colour for " + p.name }) : el("span", { class: "swatch", "aria-hidden": "true" });
    if (pick.tagName === "SPAN") pick.style.backgroundColor = p.color;
    if (pick.tagName === "INPUT") pick.addEventListener("input", () => { mcColors[p.material] = pick.value; if (tab === "multi") applyColours(); });
    return el("li", {}, pick, el("span", {}, el("strong", { text: p.name }), " · " + p.filament + (p.regions ? " · " + p.regions : "")));
  }));
  $("mc-reset").hidden = !real;
  $("mc-buy").replaceChildren(...(live.length ? live.map(([k, n]) => el("a", { href: m.multicolor.listings[k], target: "_blank", rel: "noopener", text: n + " · multicolor" + (m.price ? " · $" + (m.prices?.[k] || m.price).toFixed(2) : "") })) :
    [el("p", { text: "No multicolor listing yet. Single-color links are on the Single color tab." })]));
}
$("mc-reset").onclick = () => { mcColors = {}; if (current) drawMulticolor(current); applyColours(); };

function closeViewer() {
  if (dlg.open) dlg.close();
}
dlg.addEventListener("close", () => {
  document.title = "3d.islam.museum · The Printable Museum of Islamic Heritage";
  if (location.hash) history.replaceState(null, "", location.pathname + location.search);
  if (lastFocus) lastFocus.focus();
});
dlg.querySelector(".close").onclick = closeViewer;
dlg.addEventListener("click", e => { if (e.target === dlg) closeViewer(); });

function openFromHash() {
  const id = decodeURIComponent(location.hash.slice(1));
  const m = models.find(x => x.id === id);
  if (m) open(m); else closeViewer();
}
addEventListener("hashchange", openFromHash);
let t; q.addEventListener("input", () => { clearTimeout(t); t = setTimeout(draw, 120); });
onlyPreview.addEventListener("change", draw);
