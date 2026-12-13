import { api } from "./api.js";
import { resources } from "./resources.js";

gsap.registerPlugin(ScrollTrigger);

const $ = (s) => document.querySelector(s);
const homeView = $("#home-view");
const resView = $("#resource-view");
const billingView = $("#billing-view");
const dashboardView = $("#dashboard-view");
const show = (v) =>
  [homeView, resView, billingView, dashboardView].forEach((x) => x.classList.toggle("d-none", x !== v));
const modal = new bootstrap.Modal($("#form-modal"));

let name, cfg, rows = [], lookups = {}, editingId = null, query = "", showAll = false;
const LIMIT = 10;
let heroPlayed = false, homeLoaded = false;

// ---------- Utilitaires ----------
const clean = (v) => {
  if (v === null || v === undefined) return "";
  if (typeof v === "string" && v.endsWith("GMT")) return new Date(v).toISOString().slice(0, 10);
  return v;
};
const esc = (v) =>
  String(clean(v)).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const showError = (msg) => {
  const box = $("#res-error");
  box.textContent = msg;
  box.classList.toggle("d-none", !msg);
};

// ---------- Navbar ----------
$("#nav-links").innerHTML = Object.entries(resources)
  .map(([key, r]) => `<li><a class="dropdown-item" href="#${key}">${r.label}</a></li>`)
  .join("");

window.addEventListener("scroll", () =>
  $("#mainnav").classList.toggle("scrolled", window.scrollY > 10)
);

// Boutons "magnétiques" (GSAP) : le bouton suit légèrement la souris
function magnetic(root = document) {
  root.querySelectorAll(".btn-cta, .btn-soft").forEach((b) => {
    if (b.dataset.mag) return;
    b.dataset.mag = 1;
    const xTo = gsap.quickTo(b, "x", { duration: 0.4, ease: "power3" });
    const yTo = gsap.quickTo(b, "y", { duration: 0.4, ease: "power3" });
    b.addEventListener("mousemove", (e) => {
      const r = b.getBoundingClientRect();
      xTo((e.clientX - r.left - r.width / 2) * 0.25);
      yTo((e.clientY - r.top - r.height / 2) * 0.35);
    });
    b.addEventListener("mouseleave", () => { xTo(0); yTo(0); });
  });
}
async function showBilling() {
  show(billingView);
  try {
    const data = await api.list("invoices/summary");
    const money = (v) => Number(v).toFixed(2);
    $("#bill-body").innerHTML = data.map((r) => `
      <tr>
        <td>${r.id}</td><td>${esc(r.invoice_date)}</td><td>${esc(r.patient)}</td>
        <td>${money(r.total)}</td><td>${money(r.paid)}</td>
        <td class="${r.remaining > 0 ? "text-danger fw-bold" : "text-success"}">${money(r.remaining)}</td>
        <td><span class="badge ${r.status === "paid" ? "bg-success" : "bg-warning text-dark"}">${esc(r.status)}</span></td>
      </tr>`).join("");

    const sum = (k) => data.reduce((a, r) => a + Number(r[k]), 0);
    [["total", "bill-total"], ["paid", "bill-paid"], ["remaining", "bill-rest"]].forEach(([k, id]) => {
      const el = $("#" + id), o = { v: 0 };
      gsap.to(o, { v: sum(k), duration: 1.2, ease: "power2.out", onUpdate: () => (el.textContent = o.v.toFixed(2)) });
    });
    gsap.from("#bill-body tr", { opacity: 0, y: 15, stagger: 0.05, duration: 0.4 });
  } catch (e) { alert(e.message); }
}

// Lien dans le menu Gestion
$("#nav-links").insertAdjacentHTML("afterbegin",
  '<li><a class="dropdown-item fw-bold" href="#billing">💳 Facturation</a></li><li><hr class="dropdown-divider"></li>');
// ---------- Routeur ----------
function route() {
  const key = location.hash.slice(1) || "home";
  document.querySelectorAll(".navbar .nav-link").forEach((a) =>
    a.classList.toggle("active", a.hash === "#" + key)
  );
  window.scrollTo(0, 0);
  if (key === "billing") return showBilling();
  if (key === "dashboard") return showDashboard();
  if (key === "home" || !resources[key]) return showHome();
  showResource(key);
}
window.addEventListener("hashchange", route);

// ---------- Accueil ----------
const specIcons = {
  Cardiology: "bi-heart-pulse", Dermatology: "bi-bandaid", Pediatrics: "bi-emoji-smile",
  "General Medicine": "bi-clipboard2-pulse", Ophthalmology: "bi-eye",
};

async function showHome() {
  show(homeView);

  if (!heroPlayed) {
    heroPlayed = true;
    const tl = gsap.timeline({ defaults: { ease: "power3.out" } });
    tl.from(".hero-anim", { y: 40, opacity: 0, duration: 0.8, stagger: 0.12 })
      .from(".hero-card", { x: 60, opacity: 0, duration: 0.9 }, 0.3);
    gsap.to(".rating-badge", { y: -8, duration: 2, repeat: -1, yoyo: true, ease: "sine.inOut" });
    gsap.to(".blob", {
      x: "random(-40, 40)", y: "random(-40, 40)", duration: "random(3, 5)",
      repeat: -1, yoyo: true, ease: "sine.inOut", stagger: 0.4,
    });
    gsap.fromTo("#pulse", { strokeDashoffset: 520 },
      { strokeDashoffset: 0, duration: 2.2, repeat: -1, ease: "none" });
    magnetic();
  }

  if (homeLoaded) return ScrollTrigger.refresh();

  try {
    const [patients, doctors, appointments, specialties] = await Promise.all(
      ["patients", "doctors", "appointments", "specialties"].map((k) => api.list(k))
    );
    homeLoaded = true;

    // Compteurs animés
    [["patients", patients], ["doctors", doctors], ["appointments", appointments]].forEach(([k, d]) => {
      const el = $(`#stat-${k}`), o = { v: 0 };
      gsap.to(o, { v: d.length, duration: 1.4, ease: "power2.out", onUpdate: () => (el.textContent = Math.round(o.v)) });
    });

    // Spécialités
    $("#spec-grid").innerHTML = specialties.map((s) => `
      <div class="col-6 col-md-4 col-lg reveal-item">
        <a class="spec-card" href="#doctors"><i class="bi ${specIcons[s.name] || "bi-plus-circle"}"></i>${esc(s.name)}</a>
      </div>`).join("");

    // Médecins (3 premiers)
    $("#doc-grid").innerHTML = doctors.slice(0, 3).map((d) => {
      const spec = specialties.find((s) => s.id === d.specialty_id);
      return `
      <div class="col-md-6 col-lg-4 reveal-item">
        <div class="doc-card">
          <div class="doc-top"><div class="avatar">${esc(d.first_name[0])}${esc(d.last_name[0])}</div></div>
          <div class="doc-body">
            <h5>Dr. ${esc(d.first_name)} ${esc(d.last_name)}</h5>
            <div class="doc-spec">${esc(spec ? spec.name : "")}</div>
            <span class="verified"><i class="bi bi-patch-check-fill"></i> Diplôme vérifié</span>
            <div class="d-flex gap-2 justify-content-center">
              <a href="#doctors" class="btn btn-soft btn-sm">Profil</a>
              <a href="#appointments" class="btn btn-cta btn-sm">Consulter</a>
            </div>
          </div>
        </div>
      </div>`;
    }).join("");
    magnetic(homeView);
  } catch (e) { /* API éteinte : l'accueil reste affiché */ }

  // Apparition au scroll
  gsap.utils.toArray(".reveal").forEach((el) =>
    gsap.from(el, {
      y: 40, opacity: 0, duration: 0.8, ease: "power3.out",
      scrollTrigger: { trigger: el, start: "top 88%" }
    })
  );
  ["#spec-grid", "#doc-grid"].forEach((g) => {
    const items = document.querySelectorAll(`${g} .reveal-item`);
    if (items.length)
      gsap.from(items, {
        y: 50, opacity: 0, duration: 0.7, stagger: 0.12, ease: "power3.out",
        scrollTrigger: { trigger: g, start: "top 85%" }
      });
  });
  ScrollTrigger.refresh();
}

// ---------- Page CRUD ----------
async function showResource(key) {
  name = key;
  cfg = resources[key];
  show(resView);
  query = "";
  showAll = false;
  $("#res-search").value = "";
  showError("");

  $("#res-title").textContent = cfg.label;
  $("#res-head").innerHTML =
    "<th>ID</th>" + cfg.fields.map((f) => `<th>${f.label}</th>`).join("") + "<th></th>";

  const sources = [...new Set(cfg.fields.filter((f) => f.type === "fk").map((f) => f.source))];
  try {
    const [data, ...lk] = await Promise.all([api.list(name), ...sources.map((s) => api.list(s))]);
    rows = data.reverse();   // les plus récents en premier
    lookups = Object.fromEntries(sources.map((s, i) => [s, lk[i]]));
    renderTable();
    gsap.from(resView, { opacity: 0, y: 20, duration: 0.4 });
    gsap.from("#res-body tr", { opacity: 0, y: 15, stagger: 0.04, duration: 0.4 });
    magnetic(resView);
  } catch (e) {
    showError(e.message);
  }
}

const fkLabel = (f, item) => f.display.map((d) => clean(item[d])).join(" ");

const cellText = (r, f) => {
  if (f.type !== "fk") return clean(r[f.name]);
  const item = (lookups[f.source] || []).find((x) => x.id === r[f.name]);
  return item ? fkLabel(f, item) : r[f.name];
};

const rowText = (r) => cfg.fields.map((f) => cellText(r, f)).join(" ").toLowerCase();

function renderTable() {
  const list = rows.filter((r) => rowText(r).includes(query));
  const visible = showAll ? list : list.slice(0, LIMIT);

  $("#res-body").innerHTML = visible
    .map((r) => `<tr>
      <td>${r.id}</td>
      ${cfg.fields.map((f) => `<td>${esc(cellText(r, f))}</td>`).join("")}
      <td class="text-nowrap">
        <button class="btn btn-sm btn-outline-primary" data-edit="${r.id}">Modifier</button>
        <button class="btn btn-sm btn-outline-danger" data-del="${r.id}">Supprimer</button>
      </td></tr>`)
    .join("");

  $("#res-count").textContent = `${visible.length} sur ${list.length}`;
  $("#btn-more").classList.toggle("d-none", list.length <= LIMIT);
  $("#btn-more").textContent = showAll ? "Réduire" : "Afficher tout";
}
$("#btn-more").addEventListener("click", () => {
  showAll = !showAll;
  renderTable();
});

$("#res-search").addEventListener("input", (e) => {
  query = e.target.value.toLowerCase();
  renderTable();
});

$("#res-body").addEventListener("click", async (e) => {
  const editId = e.target.dataset.edit;
  const delId = e.target.dataset.del;
  if (editId) openForm(rows.find((r) => r.id == editId));
  if (delId && confirm("Supprimer cet enregistrement ?")) {
    try { await api.remove(name, delId); showResource(name); }
    catch (err) { showError(err.message); }
  }
});

$("#btn-add").addEventListener("click", () => openForm(null));

// ---------- Formulaire ----------
function openForm(row) {
  editingId = row ? row.id : null;
  $("#modal-title").textContent = row ? "Modifier" : "Ajouter";
  const optional = ["description", "notes", "adress", "reason"];

  $("#form-fields").innerHTML = cfg.fields.map((f) => {
    const val = row ? esc(row[f.name]) : "";
    const req = optional.includes(f.name) ? "" : "required";
    let input;
    if (f.type === "fk") {
      input = `<select class="form-select" name="${f.name}" ${req}>
        <option value="">-- Choisir --</option>
        ${(lookups[f.source] || []).map((x) =>
        `<option value="${x.id}" ${x.id == (row && row[f.name]) ? "selected" : ""}>${esc(fkLabel(f, x))}</option>`).join("")}</select>`;
    } else if (f.type === "select") {
      input = `<select class="form-select" name="${f.name}" ${req}>
        <option value="">-- Choisir --</option>
        ${f.options.map((o) => `<option ${o === (row && row[f.name]) ? "selected" : ""}>${o}</option>`).join("")}</select>`;
    } else {
      input = `<input class="form-control" type="${f.type}" name="${f.name}" value="${val}"
                ${f.type === "number" ? 'step="0.01"' : ""} ${req}>`;
    }
    return `<div class="mb-3"><label class="form-label fw-medium">${f.label}</label>${input}</div>`;
  }).join("");
  modal.show();
  if (name === "invoice_items") {
    const sel = $('#form-fields [name="service_id"]');
    const price = $('#form-fields [name="unit_price"]');
    sel.addEventListener("change", () => {
      const s = lookups.services.find((x) => x.id == sel.value);
      if (s) price.value = s.price;
    });
  }
}

$("#res-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const body = Object.fromEntries(new FormData(e.target));
  try {
    if (editingId) await api.update(name, editingId, body);
    else await api.create(name, body);
    modal.hide();
    showResource(name);
  } catch (err) {
    modal.hide();
    showError(err.message);
  }
});

// ---------- Tableau de bord ----------
const countUp = (sel, v, d = 0) => {
  const el = $(sel), o = { v: 0 };
  gsap.to(o, { v, duration: 1.2, ease: "power2.out", onUpdate: () => (el.textContent = o.v.toFixed(d)) });
};

const statusColor = { completed: "bg-success", confirmed: "bg-primary", pending: "bg-warning text-dark", cancelled: "bg-secondary" };

async function showDashboard() {
  show(dashboardView);
  try {
    const [patients, appts, bills] = await Promise.all(
      ["patients", "appointments/details", "invoices/summary"].map((k) => api.list(k))
    );
    const sum = (k) => bills.reduce((a, r) => a + Number(r[k]), 0);
    countUp("#dash-patients", patients.length);
    countUp("#dash-pending", appts.filter((a) => a.status === "pending").length);
    countUp("#dash-paid", sum("paid"), 2);
    countUp("#dash-rest", sum("remaining"), 2);

    $("#dash-body").innerHTML = appts.map((a) => `
      <tr>
        <td>${esc(a.appointment_date)}</td><td>${esc(a.appointment_time)}</td>
        <td>${esc(a.patient)}</td><td>Dr. ${esc(a.doctor)}</td><td>${esc(a.reason)}</td>
        <td><span class="badge ${statusColor[a.status] || "bg-secondary"}">${esc(a.status)}</span></td>
      </tr>`).join("");
    gsap.from("#dash-body tr", { opacity: 0, y: 15, stagger: 0.05, duration: 0.4 });
  } catch (e) { alert(e.message); }
}

route();