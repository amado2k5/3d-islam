"use strict";
const STORES = [["crealitycloud","Creality Cloud"],["makerworld","MakerWorld"],["printables","Printables"],["cults3d","Cults3D"],["thingiverse","Thingiverse"],["thangs","Thangs"],["myminifactory","MyMiniFactory"]];
const $ = id => document.getElementById(id);
const grid = $("grid"), filters = $("filters"), dlg = $("viewer"), q = $("q"), onlyPreview = $("only-preview");
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
let models = [], cat = "All", lastFocus = null;

const isHttps = u => typeof u === "string" && /^https:\/\/[^\s]+$/.test(u);
const listings = m => STORES.filter(([k]) => isHttps(m.listings && m.listings[k]));
const availability = m => listings(m).length ? "buy" : (m.preview ? "preview" : "research");
const LABEL = { buy: "Available to print", preview: "3D preview · not yet for sale", research: "In research" };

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
    "Being researched. A 3D preview will appear here once a printable model passes checks.";
  $("v-fit").textContent = m.fit || "";
  const mv = $("mv"), none = $("no-model");
  if (m.preview) {
    mv.hidden = false; none.hidden = true;
    mv.setAttribute("alt", "Interactive 3D preview of " + m.name);
    if (m.poster) mv.setAttribute("poster", m.poster); else mv.removeAttribute("poster");
    mv.src = m.preview;
    if (reduceMotion) mv.removeAttribute("auto-rotate"); else mv.setAttribute("auto-rotate", "");
  } else { mv.removeAttribute("src"); mv.hidden = true; none.hidden = false; }
  const ls = listings(m);
  $("v-buy").replaceChildren(...(ls.length ? ls.map(([k, n]) => el("a", { href: m.listings[k], target: "_blank", rel: "noopener", text: n + (((m.prices && m.prices[k]) || m.price) ? " · $" + ((m.prices && m.prices[k]) || m.price).toFixed(2) : "") })) :
    [el("p", { text: "Not listed on any marketplace yet." })]));
  const cr = m.credits || [];
  $("v-credits-wrap").hidden = !cr.length;
  $("v-credits").replaceChildren(...cr.map(c => el("li", {}, isHttps(c.url) ? el("a", { href: c.url, target: "_blank", rel: "noopener", text: c.title }) : c.title, " · " + [c.author, c.license, c.date].filter(Boolean).join(" · "))));
  if (!dlg.open) dlg.showModal();
  document.title = m.name + " · 3d.islam.museum";
}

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
