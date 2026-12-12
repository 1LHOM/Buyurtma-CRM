"use strict";

const paths = {
  monitor: '<rect x="3" y="3" width="18" height="13" rx="1.5"/><path d="M8 21h8m-6-5-1 5m5-5 1 5M5 21h14"/>',
  home: '<path d="m3 10 9-7 9 7M5 9v12h5v-7h4v7h5V9"/>',
  clipboard: '<rect x="5" y="4" width="14" height="18" rx="2"/><rect x="9" y="2" width="6" height="4" rx="1"/><path d="M9 11h6m-6 4h6"/>',
  calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 2v6m10-6v6M3 11h18"/>',
  "calendar-lines": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 2v6m10-6v6M3 11h18m-13 4h8m-8 3h5"/>',
  users: '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2m20 0v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/><circle cx="9" cy="7" r="4"/>',
  user: '<path d="M20 21v-2a6 6 0 0 0-6-6h-4a6 6 0 0 0-6 6v2"/><circle cx="12" cy="6" r="4"/>',
  chart: '<path d="M3 21V12h5v9M9 21V7h5v14m1 0V3h5v18H3"/>',
  search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
  bell: '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9M10 21h4"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
  settings: '<path d="m9 3 1-2h4l1 2 3 1 2-1 2 3-1 2 1 3 2 1v3l-2 1-1 3 1 2-3 2-2-1-3 1-1 2h-4l-1-2-3-1-2 1-2-3 1-2-1-3-2-1v-3l2-1 1-3-1-2 3-2 2 1Z" transform="translate(2 2) scale(.83)"/><circle cx="12" cy="12" r="3.5"/>',
  coins: '<ellipse cx="15" cy="5" rx="7" ry="3"/><path d="M8 5v5c0 1.7 3.1 3 7 3s7-1.3 7-3V5m-7 8v5c3.9 0 7-1.3 7-3v-5"/><path d="M8 9c-3.9 0-7 1.3-7 3s3.1 3 7 3c2.8 0 5.2-.7 6.3-1.8M1 12v5c0 1.7 3.1 3 7 3s7-1.3 7-3M1 17v3c0 1.7 3.1 3 7 3s7-1.3 7-3v-3" transform="translate(1 -1) scale(.95)"/>',
  file: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6M8 13h8m-8 4h6"/>',
  document: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6M8 12h3m-3 4h8m-8 3h8M8 5h2m-2 3h2"/>',
  wrench: '<path d="M14.7 6.3a5.5 5.5 0 0 1 6.6-3.1L18 6.5 17.5 10 14 10.5l-3.3-3.3A5.5 5.5 0 0 1 14.7 6.3Z"/><path d="m10.7 7.2-8 8a3 3 0 0 0 4.2 4.2l8-8M5 17l1-1"/>',
  palette: '<path d="M12 3a9 9 0 1 0 0 18h1a2 2 0 0 0 1.5-3.3 1.7 1.7 0 0 1 1.3-2.7H18a4 4 0 0 0 4-4 9 9 0 0 0-10-8Z"/><circle cx="7" cy="10" r=".6"/><circle cx="11" cy="6.5" r=".6"/><circle cx="16" cy="8" r=".6"/><circle cx="6.5" cy="15" r=".6"/>',
  layers: '<path d="m12 3 10 5-10 5L2 8Zm-10 9 10 5 10-5M2 16l10 5 10-5"/>',
  printer: '<path d="M6 9V3h12v6M6 18H3V9h18v9h-3"/><path d="M6 14h12v7H6Zm11-2h1"/>',
  laptop: '<rect x="4" y="3" width="16" height="13" rx="2"/><path d="m4 16-3 5h22l-3-5M9 19h6"/>',
  keyboard: '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M6 9h.1M10 9h.1M14 9h.1M18 9h.1M6 12h.1M10 12h.1M14 12h.1M18 12h.1M7 16h10"/>',
  mouse: '<rect x="6" y="2" width="12" height="20" rx="6"/><path d="M12 2v7M6 9h12"/>',
  smartphone: '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M10 5h4M11 19h2"/>',
  globe: '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M5 7h14M5 17h14"/>',
  code: '<path d="m8 6-6 6 6 6m8-12 6 6-6 6m-3-14-2 16"/>',
  image: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8" cy="8" r="2"/><path d="m21 15-6-6L3 21"/>',
  camera: '<path d="M8 5 9 2h6l1 3h5v16H3V5Z"/><circle cx="12" cy="13" r="4"/>',
  video: '<rect x="2" y="5" width="14" height="14" rx="2"/><path d="m16 10 6-4v12l-6-4"/>',
  headphones: '<path d="M3 14v-3a9 9 0 0 1 18 0v3"/><rect x="3" y="12" width="4" height="9" rx="2"/><rect x="17" y="12" width="4" height="9" rx="2"/>',
  wifi: '<path d="M2 8a16 16 0 0 1 20 0M5 12a11 11 0 0 1 14 0m-11 4a6 6 0 0 1 8 0"/><circle cx="12" cy="20" r="1"/>',
  "hard-drive": '<path d="m5 3-3 12v6h20v-6L19 3ZM2 15h20m-5 3h.1m-4 0h.1"/>',
  shield: '<path d="m12 2 9 4v6c0 6-9 10-9 10S3 18 3 12V6Z"/><path d="m8 12 3 3 5-6"/>',
  "circle-check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
  check: '<path d="m5 12 4 4L19 6"/>',
  "check-shield": '<path d="m12 2 8 3v6c0 6-8 11-8 11S4 17 4 11V5Zm-4 9 3 3 5-6"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  save: '<path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h12l4 4v12a2 2 0 0 1-2 2Z"/><path d="M7 3v6h10V3M7 21v-8h10v8M13 3v4"/>',
  phone: '<path d="m5 3 4 4-2 3a16 16 0 0 0 7 7l3-2 4 4-2 3C9 22 2 15 2 5Z"/>',
  "chevron-right": '<path d="m9 5 7 7-7 7"/>',
  "chevron-left": '<path d="m15 5-7 7 7 7"/>',
  chevrons: '<path d="m9 9 3-3 3 3m-6 6 3 3 3-3"/>',
  "arrow-up": '<path d="m7 10 5-5 5 5m-5-5v14"/>',
  "arrow-down": '<path d="m7 14 5 5 5-5m-5 5V5"/>',
  more: '<circle cx="12" cy="5" r=".7"/><circle cx="12" cy="12" r=".7"/><circle cx="12" cy="19" r=".7"/>',
  edit: '<path d="m16 3 5 5-12 12-6 1 1-6Zm-2 2 5 5"/>',
  trash: '<path d="M3 6h18M9 6V3h6v3M5 6l1 15h12l1-15M10 10v7m4-7v7"/>',
  download: '<path d="M12 3v12m-5-5 5 5 5-5M3 16v5h18v-5"/>',
  lock: '<rect x="5" y="10" width="14" height="12" rx="2"/><path d="M8 10V6a4 4 0 0 1 8 0v4m-4 5v3"/>',
  menu: '<path d="M3 6h18M3 12h18M3 18h18"/>',
  x: '<path d="m6 6 12 12M6 18 18 6"/>',
  inbox: '<path d="m3 3-2 12v6h22v-6L21 3ZM1 15h6l2 3h6l2-3h6"/>',
};
const $ = (s, root = document) => root.querySelector(s);
const $$ = (s, root = document) => [...root.querySelectorAll(s)];
const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const icon = name => `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">${paths[name] || paths.file}</svg>`;
const hydrateIcons = (root = document) => $$('[data-icon]', root).forEach(el => el.innerHTML = icon(el.dataset.icon));
const money = value => new Intl.NumberFormat("fr-FR", {maximumFractionDigits: 0}).format(value).replace(/\u202f|\u00a0/g, " ");
const months = ["yan", "fev", "mar", "apr", "may", "iyn", "iyl", "avg", "sen", "okt", "noy", "dek"];
const longMonths = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"];
const weekdays = ["yakshanba", "dushanba", "seshanba", "chorshanba", "payshanba", "juma", "shanba"];
const statusLabels = {received:"Qabul qilindi", progress:"Jarayonda", scheduled:"Rejalashtirilgan", completed:"Yakunlangan"};
const statusIcons = {received:"circle-check", progress:"settings", scheduled:"clock", completed:"check"};
const state = {orders:[], services:[], customers:[], today:"", page:"buyurtmalar", tab:"active", search:"", status:"", service:"", dateOnly:false, sort:1, pagination:1, pageSize:8, editing:null, calendarMonth:null, calendarYear:null, loaded:false};

function localDate(value) { return new Date(`${value.slice(0,10)}T12:00:00`); }
function dateLabel(value) { const d = localDate(value); return `${d.getDate()} ${months[d.getMonth()]} ${d.getFullYear()}`; }
function pill(order) { return `<span class="status-pill ${esc(order.status)}">${icon(statusIcons[order.status])}${esc(statusLabels[order.status])}</span>`; }
function statusControls(order) {
  return `<div class="inline-status-controls"><div class="inline-status-select ${esc(order.status)}">${icon(statusIcons[order.status])}<select data-status-order="${order.id}" aria-label="#${order.number} buyurtma holati">${Object.entries(statusLabels).map(([value,label]) => `<option value="${value}"${value === order.status ? " selected" : ""}>${esc(label)}</option>`).join("")}</select></div>${order.status !== "completed" ? `<button class="complete-order-button" data-complete="${order.id}" aria-label="#${order.number} buyurtmani yakunlash" title="Buyurtmani yakunlash">${icon("check")}<span>Yakunlash</span></button>` : ""}</div>`;
}
function serviceBadge(order) { return `<span class="service-badge ${esc(order.icon)}">${icon(order.icon)}</span>`; }
function customerCell(order) { return `<div class="customer-cell">${serviceBadge(order)}<div class="customer-details"><strong class="service-title">${esc(order.service.toLocaleUpperCase("uz"))}</strong><small>${esc(order.name)}</small></div></div>`; }
function paymentCell(order, interactive = true) {
  const amount = order.amount_paid || 0, balance = order.price - amount;
  const label = order.paid ? "To‘langan" : amount ? "Qisman to‘langan" : "Kutilmoqda";
  const color = order.paid ? "paid" : amount ? "partial" : "unpaid";
  const content = `${icon(order.paid ? "check" : amount ? "coins" : "clock")}${label}`;
  return `<div class="payment-cell">${interactive ? `<button class="payment-pill ${color}" data-pay="${order.id}" aria-label="#${order.number} to‘lov qo‘shish">${content}</button>` : `<span class="payment-pill ${color}">${content}</span>`}<small>${money(amount)} / ${money(order.price)} so‘m</small>${balance ? `<small class="payment-balance">Qoldiq: ${money(balance)} so‘m</small>` : ""}<button class="payment-history-link" data-pay="${order.id}" aria-label="#${order.number} to‘lovlar tarixi">${icon("clock")}To‘lovlar tarixi</button></div>`;
}
let paymentOrder = null, paymentRequest = null;
function openPayment(id) {
  const order = state.orders.find(o => o.id === Number(id));
  if (!order) return;
  paymentOrder = order.id; paymentRequest = crypto.randomUUID();
  $("#payment-form").reset(); $("#payment-error").hidden = true;
  $("#payment-title").textContent = "To‘lovlar tarixi";
  $("#payment-order-label").textContent = `#${order.number} · ${order.name} · ${order.service}`;
  $("#payment-summary").innerHTML = `<div><span>Buyurtma narxi</span><strong>${money(order.price)} so‘m</strong></div><div><span>To‘langan</span><strong>${money(order.amount_paid)} so‘m</strong></div><div><span>Qolgan qarz</span><strong>${money(order.balance)} so‘m</strong></div>`;
  $("#payment-amount").max = order.balance;
  $("#payment-form").hidden = order.balance <= 0;
  if (!$("#payment-dialog").open) $("#payment-dialog").showModal();
  loadPaymentHistory(order.id);
}
let historyRequest = 0;
async function loadPaymentHistory(id) {
  const request = ++historyRequest;
  $("#payment-history").innerHTML = '<p class="history-message" role="status">To‘lovlar yuklanmoqda…</p>';
  try {
    const result = await api(`/api/orders/${id}/payments/`);
    if (request !== historyRequest || paymentOrder !== id) return;
    const order = result.order;
    state.orders = state.orders.map(o => o.id === id ? order : o);
    $("#payment-summary").innerHTML = `<div><span>Buyurtma narxi</span><strong>${money(order.price)} so‘m</strong></div><div><span>To‘langan</span><strong>${money(order.amount_paid)} so‘m</strong></div><div><span>Qolgan qarz</span><strong>${money(order.balance)} so‘m</strong></div>`;
    $("#payment-amount").max = order.balance;
    $("#payment-form").hidden = order.balance <= 0;
    $("#payment-history").innerHTML = result.payments.length ? `<div class="table-scroll"><table class="payment-history-table"><thead><tr><th>Sana va vaqt</th><th>To‘lov</th><th>Jami to‘langan</th></tr></thead><tbody>${result.payments.map(p => `<tr><td><time datetime="${esc(p.created_at)}">${dateLabel(p.created_at)}<small>${p.created_at.slice(11,19)}</small></time></td><td class="${p.amount < 0 ? "payment-adjustment" : "payment-receipt"}">${p.amount > 0 ? "+" : ""}${money(p.amount)} so‘m${p.amount < 0 ? '<small>To‘lov tuzatildi</small>' : ""}</td><td>${money(p.running_total)} so‘m</td></tr>`).join("")}</tbody></table></div>` : '<p class="history-message">Hozircha to‘lov qayd etilmagan.</p>';
  } catch(error) {
    if (request !== historyRequest || paymentOrder !== id) return;
    $("#payment-history").innerHTML = `<div class="form-error" role="alert">${esc(error.message)}<button type="button" class="subtle-button" id="retry-payment-history">Qayta yuklash</button></div>`;
    $("#retry-payment-history").onclick = () => loadPaymentHistory(id);
  }
}
function empty(message = "Buyurtmalar topilmadi", detail = "Qidiruv yoki filtrlarni o‘zgartirib ko‘ring.") { return `<div class="empty-state">${icon("inbox")}<strong>${esc(message)}</strong><p>${esc(detail)}</p></div>`; }
function toast(message, error = false) {
  const el = document.createElement("div");
  el.className = `toast${error ? " error" : ""}`;
  el.innerHTML = `${icon(error ? "x" : "circle-check")}<span>${esc(message)}</span>`;
  $("#toasts").append(el);
  setTimeout(() => el.remove(), 4500);
}
async function api(url, method = "GET", body) {
  const csrf = $("[name=csrfmiddlewaretoken]").value;
  const response = await fetch(url, {method, credentials:"same-origin", headers:{"Content-Type":"application/json", "X-CSRFToken":csrf}, ...(body ? {body:JSON.stringify(body)} : {})});
  const data = await response.json().catch(() => ({}));
  if (response.status === 401) { location.href = data.login_url || "/kirish/"; throw new Error("Hisobingizga kiring."); }
  if (!response.ok) {
    const labels = {name:"Mijoz", phone:"Telefon", service:"Xizmat", service_name:"Xizmat nomi", service_icon:"Xizmat ikonkasi", amount:"To‘lov summasi", amount_paid:"To‘langan summa", price:"Narxi", deadline:"Muddat", status:"Holati", note:"Izoh"};
    throw new Error(data.errors ? Object.entries(data.errors).map(([key, errors]) => `${labels[key] || key}: ${errors.join(" ")}`).join("\n") : data.error || "Amal bajarilmadi. Qayta urinib ko‘ring.");
  }
  return data;
}
async function loadData(initial = false) {
  const data = await api("/api/data/");
  Object.assign(state, {orders:data.orders, services:data.services, customers:data.customers, today:data.today, todayRevenue:data.today_revenue, loaded:true});
  if (initial) {
    const today = localDate(data.today);
    state.calendarMonth = today.getMonth(); state.calendarYear = today.getFullYear();
    $("#today-label").textContent = `${today.getDate()} ${longMonths[today.getMonth()]} ${today.getFullYear()}, ${weekdays[today.getDay()]}`;
    $("#deadline-date").value = state.today;
    renderServiceIconPicker(data.service_icons, "monitor");
    $("#profile").innerHTML = `<h3>${esc(data.user)}</h3><p>Xizmat markazi boshqaruvchisi</p><a class="subtle-button" href="/admin/">Django boshqaruv paneli ${icon("chevron-right")}</a>${data.authenticated ? `<form action="/chiqish/" method="post"><input type="hidden" name="csrfmiddlewaretoken" value="${esc($("[name=csrfmiddlewaretoken]").value)}"><button class="subtle-button">Hisobdan chiqish</button></form>` : ""}`;
  }
  $("#customer-suggestions").innerHTML = state.customers.map(c => `<option value="${esc(c.name)}">${esc(c.phone)}</option>`).join("");
  $("#service-suggestions").innerHTML = state.services.map(s => `<option value="${esc(s.name)}"></option>`).join("");
  $("#service-filter").innerHTML = '<option value="">Barcha xizmatlar</option>' + state.services.map(s => `<option value="${s.id}">${esc(s.name)}</option>`).join("");
  renderStats(); renderNotifications(); renderPage();
}
function renderStats() {
  const todayOrders = state.orders.filter(o => o.deadline.startsWith(state.today));
  const revenue = state.todayRevenue || 0;
  $("#stat-today").textContent = todayOrders.length;
  $("#stat-progress").textContent = state.orders.filter(o => o.status === "progress").length;
  $("#stat-scheduled").textContent = state.orders.filter(o => o.status === "scheduled").length;
  $("#stat-revenue").innerHTML = `${money(revenue)} <small>so‘m</small>`;
  $("#nav-count").textContent = state.orders.filter(o => o.status !== "completed").length;
  $("#active-count").textContent = state.orders.filter(o => o.status !== "completed").length;
}
function filteredOrders() {
  const q = state.search.trim().toLocaleLowerCase();
  return state.orders.filter(o => {
    if (state.tab === "active" && o.status === "completed") return false;
    if (state.tab === "completed" && o.status !== "completed") return false;
    if (state.tab === "future" && (o.deadline.slice(0,10) <= state.today || o.status === "completed")) return false;
    if (state.status && o.status !== state.status) return false;
    if (state.service && String(o.service_id) !== state.service) return false;
    if (state.dateOnly && !o.deadline.startsWith(state.today)) return false;
    return !q || `${o.number} ${o.name} ${o.phone} ${o.service} ${o.note}`.toLocaleLowerCase().includes(q.replace(/^#/, ""));
  }).sort((a,b) => state.sort * (a.deadline.localeCompare(b.deadline) || a.id - b.id));
}
function orderPageNumbers(current, total) {
  if (total <= 7) return Array.from({length: total}, (_, i) => i + 1);
  const start = Math.max(2, Math.min(current - 1, total - 4));
  const end = Math.min(total - 1, Math.max(current + 1, 5));
  const numbers = [1];
  if (start > 2) numbers.push(null);
  for (let page = start; page <= end; page++) numbers.push(page);
  if (end < total - 1) numbers.push(null);
  numbers.push(total);
  return numbers;
}
function goToOrderPage(page) {
  const total = Math.max(1, Math.ceil(filteredOrders().length / state.pageSize));
  if (!Number.isSafeInteger(page) || page < 1 || page > total) return;
  state.pagination = page;
  renderOrders();
}
function renderOrders() {
  $$(".tab").forEach(el => { el.classList.toggle("active", el.dataset.tab === state.tab); el.setAttribute("aria-selected", String(el.dataset.tab === state.tab)); });
  $("#order-search").value = state.search; $("#global-search").value = state.search;
  const completedTab = state.tab === "completed";
  $("#status-filter").disabled = completedTab;
  $("#status-filter").value = completedTab ? "completed" : state.status;
  $("#service-filter").value = state.service;
  const all = filteredOrders();
  const pages = Math.max(1, Math.ceil(all.length / state.pageSize));
  state.pagination = Math.max(1, Math.min(state.pagination, pages));
  const start = (state.pagination - 1) * state.pageSize;
  const rows = all.slice(start, start + state.pageSize);
  $("#orders-body").innerHTML = rows.length ? rows.map(o => `<tr><td data-label="Buyurtma"><button class="order-number" data-edit="${o.id}" title="Buyurtmani tahrirlash">#${o.number}</button></td><td data-label="Xizmat / mijoz">${customerCell(o)}</td><td class="money" data-label="Narxi">${money(o.price)} so‘m</td><td data-label="Muddat"><div class="deadline-cell"><span>${icon("calendar")}</span><time datetime="${esc(o.deadline)}">${dateLabel(o.deadline)}<small>${o.deadline.slice(11,16)}</small></time></div></td><td data-label="Holati">${statusControls(o)}</td><td data-label="To‘lov holati">${paymentCell(o)}</td><td data-label="Amallar"><button class="row-menu-button" data-menu="${o.id}" aria-label="#${o.number} amallari" aria-expanded="false">${icon("more")}</button></td></tr>`).join("") : `<tr><td colspan="7">${empty()}</td></tr>`;
  $("#pagination-label").textContent = all.length ? `${all.length} ta buyurtmadan ${start + 1}–${Math.min(start + state.pageSize, all.length)} tasi` : "0 ta buyurtma";
  $("#page-numbers").innerHTML = orderPageNumbers(state.pagination, pages).map(page => page === null
    ? '<span class="page-ellipsis" aria-hidden="true">…</span>'
    : `<button type="button" data-order-page="${page}" aria-label="${page}-sahifa"${page === state.pagination ? ' aria-current="page"' : ''}>${page}</button>`).join("");
  $("#page-jump").max = pages;
  $("#page-jump").value = state.pagination;
  $("#page-jump").disabled = all.length === 0;
  $("#page-jump-form button").disabled = all.length === 0;
  $("#page-total").textContent = `/ ${pages}`;
  $("#page-prev").disabled = state.pagination <= 1;
  $("#page-next").disabled = state.pagination >= pages;
  $("#page-last").disabled = state.pagination >= pages;
  const activeFilters = !!(state.search || state.status || state.service || state.dateOnly);
  $("#filter-summary").hidden = !activeFilters;
  $("#filter-summary").innerHTML = `${state.dateOnly ? "Bugungi buyurtmalar · " : ""}${all.length} ta natija <button id="clear-filters">Filtrlarni tozalash ${icon("x")}</button>`;
  $("#clear-filters")?.addEventListener("click", clearFilters);
  renderUpcoming();
}
function renderUpcoming() {
  const upcoming = state.orders.filter(o => o.status === "scheduled" && o.deadline.slice(0,10) >= state.today).sort((a,b) => a.deadline.localeCompare(b.deadline)).slice(0,2);
  $("#upcoming-list").innerHTML = upcoming.length ? upcoming.map((o,i) => {
    const d = localDate(o.deadline);
    return `<div class="upcoming-item" data-edit="${o.id}" tabindex="0" role="button" aria-label="#${o.number}, ${esc(o.name)} buyurtmasi"><div class="date-tile ${i ? "pink" : ""}"><strong>${d.getDate()}</strong><small>${months[d.getMonth()]}</small></div>${serviceBadge(o)}<div class="customer-details"><strong class="service-title">${esc(o.service.toLocaleUpperCase("uz"))}</strong><small>${esc(o.name)}</small></div><span class="upcoming-time">${icon("clock")}${o.deadline.slice(11,16)}</span><strong class="money">${money(o.price)} so‘m</strong>${pill(o)}</div>`;
  }).join("") : `<p style="color:var(--muted);font-size:12px;padding:12px">Hozircha rejalashtirilgan buyurtmalar yo‘q.</p>`;
}
function renderPage() {
  const titles = {umumiy:"Umumiy", buyurtmalar:"Buyurtmalar", taqvim:"Taqvim", mijozlar:"Mijozlar", hisobot:"Hisobot"};
  $("#page-title").textContent = titles[state.page];
  document.title = `${titles[state.page]} — Xizmat paneli`;
  $$('[data-page]').forEach(el => { el.classList.toggle("active", el.dataset.page === state.page); if(el.dataset.page === state.page) el.setAttribute("aria-current", "page"); else el.removeAttribute("aria-current"); });
  $("#orders-layout").hidden = state.page !== "buyurtmalar";
  $("#secondary-view").hidden = state.page === "buyurtmalar";
  if (state.page === "buyurtmalar") renderOrders();
  else if (state.page === "taqvim") renderCalendar();
  else if (state.page === "mijozlar") renderCustomers();
  else if (state.page === "hisobot") renderReport();
  else renderOverview();
  closeRowMenu();
}
function navigate(page) {
  if (location.hash === `#${page}`) { state.page = page; renderPage(); }
  else location.hash = page;
}
function clearFilters() { Object.assign(state,{search:"",status:"",service:"",dateOnly:false,pagination:1}); renderOrders(); }
function renderServiceIconPicker(choices, selected) {
  $("#service-icon-picker").innerHTML = choices.map(item => `<label class="service-icon-option" title="${esc(item.label)}"><input type="radio" name="service_icon" value="${esc(item.value)}" aria-label="${esc(item.label)}" required${item.value === selected ? " checked" : ""}>${icon(item.value)}</label>`).join("");
  $("#service-icon").innerHTML = icon(selected);
}
function selectServiceIcon(value) {
  const input = $(`input[name=service_icon][value="${value}"]`) || $('input[name=service_icon][value="file"]');
  if (input) {input.checked = true; $("#service-icon").innerHTML = icon(input.value);}
}
function resetForm() {
  $("#order-form").reset(); state.editing = null;
  $("#initial-payment").readOnly = false;
  $("#initial-payment-hint").textContent = "ixtiyoriy";
  $("#initial-payment-help").textContent = "Qisman yoki to‘liq to‘lov summasini kiriting.";
  $("#form-title").textContent = "Yangi buyurtma";
  $("#save-label").textContent = "Saqlash";
  $("#cancel-edit").hidden = true;
  $("#completed-option").hidden = true;
  $("#form-error").hidden = true;
  $("#deadline-date").value = state.today;
  selectServiceIcon("monitor");
}
function editOrder(id) {
  const o = state.orders.find(o => o.id === Number(id));
  if (!o) return;
  state.editing = o.id;
  navigate("buyurtmalar");
  $("#form-title").textContent = `#${o.number} · Tahrirlash`;
  $("#save-label").textContent = "O‘zgarishlarni saqlash";
  $("#cancel-edit").hidden = false;
  $("#completed-option").hidden = false;
  $("#customer-name").value = o.name;
  $("#customer-phone").value = o.phone;
  $("#service").value = o.service;
  selectServiceIcon(o.icon);
  $("#price").value = o.price;
  $("#deadline-date").value = o.deadline.slice(0,10);
  $("#deadline-time").value = o.deadline.slice(11,16);
  $(`input[name=status][value="${o.status}"]`).checked = true;
  $("#initial-payment").value = o.amount_paid;
  $("#initial-payment").readOnly = true;
  $("#initial-payment-hint").textContent = "saqlangan to‘lov";
  $("#initial-payment-help").textContent = "Qo‘shimcha to‘lovni jadvaldagi to‘lov tugmasidan kiriting.";
  $("#note").value = o.note;
  $("#form-error").hidden = true;
  closeRowMenu();
  setTimeout(() => { $("#form-panel").scrollIntoView({behavior:"smooth",block:"nearest"}); $("#customer-name").focus({preventScroll:true}); }, 50);
}
function orderPayload(o) { return {name:o.name, phone:o.phone, service_name:o.service, service_icon:o.icon, price:o.price, deadline:o.deadline, status:o.status, note:o.note}; }
async function updateOrder(id, changes) {
  const o = state.orders.find(o => o.id === Number(id));
  if (!o) return;
  try { await api(`/api/orders/${o.id}/`, "PUT", {...orderPayload(o), ...changes}); await loadData(); toast("Buyurtma yangilandi"); }
  catch(e) { toast(e.message, true); }
}
const pendingStatuses = new Set();
async function changeOrderStatus(id, status) {
  id = Number(id);
  const order = state.orders.find(o => o.id === id);
  if (!order || pendingStatuses.has(id) || order.status === status) return;
  pendingStatuses.add(id);
  const controls = $$(`[data-status-order="${id}"], [data-complete="${id}"]`);
  controls.forEach(el => {el.disabled = true; el.setAttribute("aria-busy", "true");});
  try {
    const result = await api(`/api/orders/${id}/status/`, "PATCH", {status});
    state.orders = state.orders.map(o => o.id === id ? result.order : o);
    // Keep an already open edit form in sync with the quick action.
    if (state.editing === id) $(`input[name=status][value="${status}"]`).checked = true;
    renderStats(); renderNotifications(); renderPage();
    toast(status === "completed" ? "Buyurtma yakunlandi. Barcha buyurtmalar ichida ko‘rinadi." : "Buyurtma holati yangilandi");
  } catch(error) {
    if (state.page === "buyurtmalar") renderOrders();
    toast(error.message, true);
  } finally {
    pendingStatuses.delete(id);
    controls.forEach(el => {el.disabled = false; el.removeAttribute("aria-busy");});
  }
}
let pendingDelete = null;
function requestDelete(id) {
  const o = state.orders.find(o => o.id === Number(id));
  if (!o) return;
  pendingDelete = o.id;
  $("#confirm-text").textContent = `#${o.number} — ${o.name} buyurtmasini o‘chirishni tasdiqlaysizmi? Bu amalni qaytarib bo‘lmaydi.`;
  closeRowMenu(); $("#confirm-dialog").showModal();
  $("#confirm-cancel").focus();
}
function closeRowMenu() { $(".row-action-menu")?.remove(); $$('[data-menu][aria-expanded="true"]').forEach(el => el.setAttribute("aria-expanded", "false")); }
function showRowMenu(button) {
  const id = Number(button.dataset.menu);
  const wasOpen = button.getAttribute("aria-expanded") === "true";
  closeRowMenu(); if (wasOpen) return;
  button.setAttribute("aria-expanded", "true");
  const el = document.createElement("div"); el.className = "row-action-menu";
  const o = state.orders.find(o => o.id === id);
  el.innerHTML = `<button data-edit="${id}">${icon("edit")}Tahrirlash</button>${o.status !== "completed" ? `<button data-complete="${id}">${icon("circle-check")}Yakunlash</button>` : ""}<button data-pay="${id}">${icon("coins")}${o.paid ? "To‘lov ma’lumotlari" : "To‘lov qo‘shish"}</button><button class="danger" data-delete="${id}">${icon("trash")}O‘chirish</button>`;
  document.body.append(el);
  const rect = button.getBoundingClientRect();
  el.style.left = `${Math.max(8, Math.min(window.innerWidth - 198, rect.right - 190))}px`;
  el.style.top = `${Math.min(rect.bottom + 4, window.innerHeight - el.offsetHeight - 10)}px`;
}
function renderNotifications() {
  const due = state.orders.filter(o => o.status !== "completed" && o.deadline.slice(0,10) <= state.today);
  $("#notification-dot").hidden = !due.length;
  $("#notifications").innerHTML = `<h3>Bildirishnomalar <span style="color:var(--blue)">(${due.length})</span></h3>${due.length ? due.slice(0,5).map(o => `<button class="notification-item" data-edit="${o.id}"><span>${icon("clock")}</span><div><strong>#${o.number} · ${esc(o.name)}</strong><small>${esc(o.service)} · ${dateLabel(o.deadline)} ${o.deadline.slice(11,16)}</small></div></button>`).join("") : "<p>Bugun uchun ochiq buyurtmalar yo‘q.</p>"}`;
}
let editingCustomer = null;
let deletingCustomer = null;
let customerSearch = "";
let customerSort = "orders-desc";
function openCustomerForm(id = null) {
  const c = state.customers.find(c => c.id === Number(id));
  editingCustomer = c ? c.id : null;
  $("#customer-form").reset(); $("#customer-form-error").hidden = true;
  $("#customer-dialog-title").textContent = c ? "Mijozni tahrirlash" : "Mijoz qo‘shish";
  $("#customer-save-label").textContent = c ? "O‘zgarishlarni saqlash" : "Mijozni saqlash";
  $("#new-customer-name").value = c?.name || "";
  $("#new-customer-phone").value = c?.phone || "";
  $("#customer-dialog").showModal(); $("#new-customer-name").focus();
}
function requestCustomerDelete(id) {
  const c = state.customers.find(c => c.id === Number(id));
  if (!c) return;
  deletingCustomer = c.id;
  $("#customer-delete-text").textContent = `${c.name} (${c.phone}) mijozini o‘chirishni tasdiqlaysizmi?`;
  $("#customer-delete-dialog").showModal();
  $("#customer-delete-dialog [data-close-dialog]").focus();
}
function renderCustomers() {
  const ordersByCustomer = new Map();
  for (const order of state.orders) {
    if (!ordersByCustomer.has(order.customer_id)) ordersByCustomer.set(order.customer_id, []);
    ordersByCustomer.get(order.customer_id).push(order);
  }
  const summaries = new Map(state.customers.map(c => {
    const orders = ordersByCustomer.get(c.id) || [];
    return [c.id, {count: orders.length, total: orders.reduce((s, o) => s + o.price, 0),
      debt: orders.reduce((s, o) => s + o.price - (o.amount_paid || 0), 0)}];
  }));
  $("#secondary-view").innerHTML = `<div class="secondary-heading customer-heading"><div><h2>Mijozlar bazasi</h2><p>${state.customers.length} ta mijoz · qarzlar qisman to‘lovlarni hisobga oladi</p></div><div class="customer-heading-actions"><button class="subtle-button" id="export-clients">${icon("download")}CSV yuklash</button><button class="save-button" id="add-customer">${icon("plus")}Mijoz qo‘shish</button></div></div><div class="customer-toolbar"><div class="search-field secondary-search">${icon("search")}<input id="client-search" placeholder="Ism yoki telefon bo‘yicha qidirish..." aria-label="Mijozlarni qidirish"></div><label class="customer-sort-label" for="client-sort"><span>Tartiblash</span><select id="client-sort"><option value="orders-desc">Buyurtmalar: ko‘pdan kamga</option><option value="debt-desc">Qarz: ko‘pdan kamga</option><option value="debt-asc">Qarz: kamdan ko‘pga</option><option value="total-desc">Umumiy qiymat: ko‘pdan kamga</option><option value="total-asc">Umumiy qiymat: kamdan ko‘pga</option><option value="name-asc">Ism-familiya: A–Z</option><option value="name-desc">Ism-familiya: Z–A</option></select></label></div><div class="panel table-scroll"><table class="orders-table customer-list-table"><thead><tr><th>Mijoz</th><th>Telefon</th><th>Buyurtmalar</th><th>Umumiy qiymat</th><th>Qolgan qarz</th><th>Amallar</th></tr></thead><tbody id="client-grid"></tbody></table></div>`;
  const visibleCustomers = () => [...state.customers]
    .filter(c => `${c.name} ${c.phone}`.toLocaleLowerCase("uz").includes(customerSearch.trim().toLocaleLowerCase("uz")))
    .sort((a, b) => {
      const [field, direction] = customerSort.split("-");
      const compared = field === "name" ? a.name.localeCompare(b.name, "uz")
        : summaries.get(a.id)[field === "orders" ? "count" : field] - summaries.get(b.id)[field === "orders" ? "count" : field];
      return (direction === "desc" ? -compared : compared) || a.name.localeCompare(b.name, "uz") || a.id - b.id;
    });
  const render = () => {
    const customers = visibleCustomers();
    $("#client-grid").innerHTML = customers.length ? customers.map(c => {
      const summary = summaries.get(c.id);
      return `<tr><td><button class="customer-name-button" data-customer="${c.id}" aria-label="${esc(c.name)} xizmatlarini ko‘rish"><span class="initial-avatar">${esc(c.name.slice(0,1))}</span><strong>${esc(c.name)}</strong></button></td><td><a class="customer-phone-link" href="tel:${esc(c.phone)}">${esc(c.phone)}</a></td><td><span class="customer-mobile-label">Buyurtmalar</span>${summary.count} ta</td><td class="money"><span class="customer-mobile-label">Umumiy qiymat</span>${money(summary.total)} so‘m</td><td class="money ${summary.debt > 0 ? "customer-debt" : "customer-settled"}"><span class="customer-mobile-label">Qolgan qarz</span>${money(summary.debt)} so‘m</td><td><div class="customer-row-actions"><button class="subtle-button" data-customer-edit="${c.id}" aria-label="${esc(c.name)} mijozini tahrirlash">${icon("edit")}Tahrirlash</button><button class="subtle-button customer-delete-button" data-customer-delete="${c.id}" aria-label="${esc(c.name)} mijozini o‘chirish">${icon("trash")}O‘chirish</button></div></td></tr>`;
    }).join("") : `<tr><td colspan="6">${empty("Mijoz topilmadi", "Boshqa ism yoki telefon raqamini kiriting.")}</td></tr>`;
  };
  render(); $("#client-search").value = customerSearch;
  $("#client-sort").value = customerSort;
  $("#client-search").addEventListener("input", e => {customerSearch = e.target.value; render();});
  $("#client-sort").addEventListener("change", e => {customerSort = e.target.value; render();});
  $("#add-customer").onclick = () => openCustomerForm();
  $("#export-clients").addEventListener("click", () => downloadCsv("mijozlar.csv", [["Mijoz", "Telefon", "Buyurtmalar soni", "Umumiy qiymat", "Qolgan qarz"], ...visibleCustomers().map(c => {const s = summaries.get(c.id); return [c.name, c.phone, s.count, s.total, s.debt];})]));
}
function customerOrderTotals(orders) {
  const total = orders.reduce((sum, order) => sum + order.price, 0);
  const paid = orders.reduce((sum, order) => sum + (order.amount_paid || 0), 0);
  return {total, paid, balance: total - paid};
}

function showReceipt(customer, orders, scope) {
  if (!orders.length) return;
  const {total, paid, balance} = customerOrderTotals(orders);
  const issuedAt = new Date();
  const parts = new Intl.DateTimeFormat("en-GB", {
    timeZone: "Asia/Tashkent",
    day: "numeric", month: "numeric", year: "numeric",
    hour: "2-digit", minute: "2-digit", hourCycle: "h23",
  }).formatToParts(issuedAt);
  const {day, month, year, hour, minute} = Object.fromEntries(parts.map(({type, value}) => [type, value]));
  $("#receipt-paper").innerHTML = `
    <header class="receipt-paper-heading">
      <strong>Ilhomjon Erkinov Printer xizmatlari</strong>
      <span>BUYURTMALAR CHEKI</span>
      <time datetime="${issuedAt.toISOString()}">
        <span>${Number(day)} ${months[Number(month) - 1]} ${year}</span> ·
        <span class="receipt-clock">${hour}:${minute}</span>
      </time>
    </header>
    <div class="receipt-customer">
      <strong>${esc(customer.name)}</strong>
      <span>${esc(customer.phone)}</span>
      <span>${esc(scope)} · ${orders.length} ta</span>
    </div>
    <ol class="receipt-items">${orders.map(order => `
      <li>
        <span class="receipt-order-number">#${order.number}</span>
        <div class="receipt-line"><span>${esc(order.service)}</span><strong>${money(order.price)}</strong></div>
      </li>`).join("")}
    </ol>
    <dl class="receipt-totals">
      <div class="receipt-line receipt-grand-total"><dt>JAMI</dt><dd>${money(total)} so‘m</dd></div>
      <div class="receipt-line"><dt>To‘langan</dt><dd>${money(paid)} so‘m</dd></div>
      <div class="receipt-line"><dt>Qolgan qarz</dt><dd>${money(balance)} so‘m</dd></div>
    </dl>
    <footer class="receipt-paper-footer">Buyurtmalar hisoboti · Fiskal bo‘lmagan chek</footer>`;
  $("#receipt-download-error").hidden = true;
  $("#receipt-copy-status").textContent = "";
  $("#receipt-dialog").showModal();
}

$("#receipt-print").addEventListener("click", () => window.print());

function receiptImage(paper) {
  const canvas = document.createElement("canvas");
  const ctx = canvas.getContext("2d");
  const width = 640;
  const margin = 36;
  const bodyWidth = width - margin * 2;
  const commands = [];
  let y = 34;

  function write(value, {size = 24, bold = false, align = "left", x = margin, maxWidth = bodyWidth, color = "#1f211f"} = {}) {
    const font = `${bold ? "bold " : ""}${size}px ui-monospace, Consolas, monospace`;
    ctx.font = font;
    const lines = [];
    let line = "";
    for (const word of value.trim().split(/\s+/)) {
      const next = line ? `${line} ${word}` : word;
      if (ctx.measureText(next).width <= maxWidth) {
        line = next;
        continue;
      }
      if (line) lines.push(line);
      line = "";
      for (const letter of word) {
        if (line && ctx.measureText(line + letter).width > maxWidth) {
          lines.push(line);
          line = "";
        }
        line += letter;
      }
    }
    if (line) lines.push(line);
    for (const text of lines) {
      const top = y;
      commands.push(() => {
        ctx.font = font;
        ctx.fillStyle = color;
        ctx.textAlign = align;
        ctx.fillText(text, x, top);
      });
      y += Math.ceil(size * 1.32);
    }
  }

  function divider() {
    y += 10;
    const top = y;
    commands.push(() => {
      ctx.setLineDash([8, 6]);
      ctx.beginPath();
      ctx.moveTo(margin, top);
      ctx.lineTo(width - margin, top);
      ctx.stroke();
    });
    y += 14;
  }

  const centered = {align: "center", x: width / 2};
  write(paper.querySelector(".receipt-paper-heading strong").textContent, {...centered, size: 30, bold: true});
  write(paper.querySelector(".receipt-paper-heading > span").textContent, centered);
  write(paper.querySelector("time").textContent, {...centered, size: 20});
  divider();
  paper.querySelectorAll(".receipt-customer > *").forEach(el => write(el.textContent));
  divider();
  for (const item of paper.querySelectorAll(".receipt-items li")) {
    write(item.querySelector(".receipt-order-number").textContent, {size: 18, color: "#596474"});
    writeLine(item.querySelector(".receipt-line"), false);
    y += 8;
  }
  divider();
  for (const line of paper.querySelectorAll(".receipt-totals .receipt-line")) {
    writeLine(line, line.classList.contains("receipt-grand-total"));
  }
  divider();
  write(paper.querySelector(".receipt-paper-footer").textContent, {...centered, size: 18});

  function writeLine(row, bold) {
    const [label, amount] = [...row.children].map(el => el.textContent);
    const size = bold ? 27 : 23;
    ctx.font = `bold ${size}px ui-monospace, Consolas, monospace`;
    const labelWidth = bodyWidth - ctx.measureText(amount).width - 16;
    const top = y;
    write(label, {size, bold, maxWidth: labelWidth});
    const next = y;
    y = top;
    write(amount, {size, bold: true, align: "right", x: width - margin});
    y = Math.max(y, next);
  }

  canvas.width = width;
  canvas.height = y + 34;
  ctx.fillStyle = "#fffefa";
  ctx.fillRect(0, 0, width, canvas.height);
  ctx.textBaseline = "top";
  ctx.strokeStyle = "#717671";
  commands.forEach(draw => draw());
  return canvas;
}

$("#receipt-copy").addEventListener("click", async event => {
  const button = event.currentTarget;
  const status = $("#receipt-copy-status");
  button.disabled = true;
  status.textContent = "";
  try {
    if (!navigator.clipboard?.write || typeof ClipboardItem !== "function") {
      throw new Error("Image clipboard unavailable");
    }
    const canvas = receiptImage($("#receipt-paper"));
    const png = new Promise((resolve, reject) => {
      canvas.toBlob(blob => {
        if (blob) resolve(blob);
        else reject(new Error("PNG export failed"));
      }, "image/png");
    });
    await navigator.clipboard.write([new ClipboardItem({"image/png": png})]);
    status.textContent = "Chek rasmi nusxalandi.";
  } catch {
    status.textContent = "Rasmni nusxalab bo‘lmadi. JPG yuklab olish tugmasidan foydalaning.";
  } finally {
    button.disabled = false;
  }
});

$("#receipt-download").addEventListener("click", async event => {
  const button = event.currentTarget;
  const error = $("#receipt-download-error");
  button.disabled = true;
  error.hidden = true;
  try {
    const canvas = receiptImage($("#receipt-paper"));
    const blob = await new Promise(resolve => canvas.toBlob(resolve, "image/jpeg", 0.94));
    if (!blob || blob.type !== "image/jpeg") throw new Error("JPEG export failed");
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = `chek-${new Date().toISOString().replace(/[:.]/g, "-")}.jpg`;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  } catch {
    error.textContent = "JPG faylini tayyorlab bo‘lmadi. Qayta urinib ko‘ring.";
    error.hidden = false;
  } finally {
    button.disabled = false;
  }
});

function showCustomerHistory(id) {
  const customer = state.customers.find(c => c.id === Number(id));
  if (!customer) return;
  const orders = state.orders.filter(o => o.customer_id === customer.id).sort((a,b) => b.deadline.localeCompare(a.deadline));
  const {total, paid, balance} = customerOrderTotals(orders);
  $("#customer-history-content").innerHTML = `<div class="customer-dialog-heading"><div><h2 id="customer-history-title">${esc(customer.name)}</h2><a class="customer-history-phone" href="tel:${esc(customer.phone)}">${esc(customer.phone)}</a></div><button class="icon-button" data-close-dialog="customer-history-dialog" aria-label="Xizmatlar tarixini yopish">${icon("x")}</button></div><p>Buyurtma qilingan barcha xizmatlar · ${orders.length} ta buyurtma</p><div class="customer-history-summary"><div><span>Umumiy qiymat</span><strong>${money(total)} so‘m</strong></div><div><span>To‘langan</span><strong>${money(paid)} so‘m</strong></div><div><span>Qolgan qarz</span><strong>${money(balance)} so‘m</strong></div></div>${orders.length ? `<div class="receipt-order-tools">
    <button type="button" class="subtle-button" id="receipt-all">Barcha buyurtmalar cheki</button>
    <button type="button" class="subtle-button" id="receipt-selected" disabled>Tanlanganlar cheki</button>
    <span id="receipt-selection-count" role="status">0 ta tanlandi</span>
  </div><div class="table-scroll"><table class="orders-table customer-history-table" aria-label="Mijoz buyurtmalari"><thead><tr><th>Buyurtma</th><th>Xizmat</th><th>Narxi</th><th>Muddat</th><th>Holati</th><th>To‘lov</th></tr></thead><tbody>${orders.map(o => `<tr><td><div class="receipt-order-choice"><input type="checkbox" value="${o.id}" data-receipt-order aria-label="#${o.number} buyurtmasini chek uchun tanlash"><button class="order-number" data-history-edit="${o.id}">#${o.number}</button></div></td><td><div class="customer-cell">${serviceBadge(o)}<div class="customer-details"><strong>${esc(o.service)}</strong>${o.note ? `<small class="history-note">${esc(o.note)}</small>` : ""}</div></div></td><td class="money"><span class="history-field-label">Narxi</span>${money(o.price)} so‘m</td><td><span class="history-field-label">Muddat</span><div class="deadline-cell"><time datetime="${esc(o.deadline)}">${dateLabel(o.deadline)}<small>${o.deadline.slice(11,16)}</small></time></div></td><td><span class="history-field-label">Holati</span>${pill(o)}</td><td><span class="history-field-label">To‘lov</span>${paymentCell(o, false)}</td></tr>`).join("")}</tbody></table></div>` : empty("Hozircha buyurtmalar yo‘q", "Bu mijoz hali xizmat buyurtma qilmagan.")}`;
  if (orders.length) {
    const checks = $$("#customer-history-content [data-receipt-order]");
    const selectedButton = $("#receipt-selected");
    const checkedOrders = () => {
      const ids = new Set(checks.filter(input => input.checked).map(input => Number(input.value)));
      return orders.filter(order => ids.has(order.id));
    };
    checks.forEach(input => input.addEventListener("change", () => {
      const count = checkedOrders().length;
      selectedButton.disabled = count === 0;
      $("#receipt-selection-count").textContent = `${count} ta tanlandi`;
    }));
    $("#receipt-all").onclick = () => showReceipt(customer, orders, "Barcha buyurtmalar");
    selectedButton.onclick = () => showReceipt(customer, checkedOrders(), "Tanlangan buyurtmalar");
  }
  $("#customer-history-dialog").showModal();
}
function downloadCsv(filename, rows) {
  const safe = v => { const s = String(v); return '"' + (/^[\s]*[=+\-@]/.test(s) ? "'" : "") + s.replace(/"/g,'""') + '"'; };
  const blob = new Blob(["\ufeff" + rows.map(r => r.map(safe).join(",")).join("\r\n")], {type:"text/csv;charset=utf-8"});
  const a = document.createElement("a"); const url = URL.createObjectURL(blob); a.href = url; a.download = filename; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function renderCalendar() {
  const month = state.calendarMonth, year = state.calendarYear;
  const start = new Date(year, month, 1, 12); const offset = (start.getDay()+6)%7;
  const count = Math.ceil((offset + new Date(year,month+1,0).getDate()) / 7) * 7;
  let days = "";
  for (let i=0;i<count;i++) {
    const d = new Date(year, month, i-offset+1, 12);
    const key = `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,"0")}-${String(d.getDate()).padStart(2,"0")}`;
    const orders = state.orders.filter(o => o.deadline.startsWith(key));
    days += `<div class="calendar-day${d.getMonth() !== month ? " other-month" : ""}${key === state.today ? " today" : ""}"><span class="day-number">${d.getDate()}</span>${orders.map(o => `<button class="calendar-event ${o.status}" data-edit="${o.id}" title="${esc(o.name)} · ${esc(o.service)} · ${o.deadline.slice(11,16)}">${o.deadline.slice(11,16)} ${esc(o.name)}</button>`).join("")}</div>`;
  }
  $("#secondary-view").innerHTML = `<div class="secondary-heading"><div><h2>Buyurtmalar taqvimi</h2><p>Muddatlarni rejalashtiring va ishlarni nazorat qiling</p></div><button class="subtle-button" id="calendar-today">Bugun</button></div><div class="panel"><div class="calendar-toolbar"><h3>${longMonths[month]} ${year}</h3><div class="calendar-controls"><button class="subtle-button" id="calendar-prev" aria-label="Oldingi oy">${icon("chevron-left")}</button><button class="subtle-button" id="calendar-next" aria-label="Keyingi oy">${icon("chevron-right")}</button></div></div><div class="calendar-grid">${["Du","Se","Ch","Pa","Ju","Sh","Ya"].map(d=>`<div class="calendar-weekday">${d}</div>`).join("")}${days}</div></div>`;
  const changeMonth = delta => { const d = new Date(year, month+delta, 1); state.calendarMonth = d.getMonth(); state.calendarYear = d.getFullYear(); renderCalendar(); };
  $("#calendar-prev").onclick = () => changeMonth(-1); $("#calendar-next").onclick = () => changeMonth(1);
  $("#calendar-today").onclick = () => { const d=localDate(state.today); state.calendarMonth=d.getMonth();state.calendarYear=d.getFullYear();renderCalendar(); };
}
function renderReport() {
  const total = state.orders.reduce((s,o) => s+o.price,0), paid = state.orders.reduce((s,o)=>s+(o.amount_paid||0),0);
  const serviceStats = state.services.map(s => ({...s,total:state.orders.filter(o=>o.service_id===s.id).reduce((a,o)=>a+o.price,0)})).sort((a,b)=>b.total-a.total);
  const max = Math.max(1,...serviceStats.map(s=>s.total));
  $("#secondary-view").innerHTML = `<div class="secondary-heading"><div><h2>Faoliyat hisoboti</h2><p>Barcha davr uchun buyurtmalar va to‘lovlar tahlili</p></div><a class="subtle-button" href="/hisobot.csv">${icon("download")}CSV yuklash</a></div><div class="report-grid"><div class="panel report-card"><h3>Xizmatlar bo‘yicha buyurtmalar qiymati</h3>${serviceStats.map(s=>`<div class="bar-row"><span>${esc(s.name)}</span><div class="bar-track"><div class="bar-fill" style="width:${s.total/max*100}%"></div></div><strong>${money(s.total)} so‘m</strong></div>`).join("")}</div><div class="panel report-card"><h3>Moliyaviy ko‘rsatkichlar</h3><div class="report-summary"><span>Jami buyurtmalar</span><strong>${state.orders.length} ta</strong></div><div class="report-summary"><span>Umumiy qiymat</span><strong>${money(total)} so‘m</strong></div><div class="report-summary"><span>Qabul qilingan to‘lovlar</span><strong style="color:#00865c">${money(paid)} so‘m</strong></div><div class="report-summary"><span>Kutilayotgan to‘lovlar</span><strong style="color:#c77b0a">${money(total-paid)} so‘m</strong></div><div class="report-summary"><span>Yakunlangan buyurtmalar</span><strong>${state.orders.filter(o=>o.status==="completed").length} ta</strong></div></div></div><div class="panel report-card" style="margin-top:18px"><h3>Buyurtmalar holati</h3>${Object.entries(statusLabels).map(([key,label])=>{const count=state.orders.filter(o=>o.status===key).length;return `<div class="bar-row"><span>${label}</span><div class="bar-track"><div class="bar-fill" style="width:${count/Math.max(1,state.orders.length)*100}%"></div></div><strong>${count} ta</strong></div>`;}).join("")}</div>`;
}
function renderOverview() {
  const active = state.orders.filter(o => o.status !== "completed");
  const recent = [...state.orders].sort((a,b)=>b.created_at.localeCompare(a.created_at)).slice(0,5);
  const due = active.filter(o=>o.deadline.slice(0,10)<=state.today);
  const list = orders => orders.length ? orders.map(o=>`<div class="overview-order" data-edit="${o.id}" tabindex="0" role="button">${serviceBadge(o)}<div class="customer-details"><strong class="service-title">${esc(o.service.toLocaleUpperCase("uz"))}</strong><small>#${o.number} · ${esc(o.name)} · ${o.deadline.slice(11,16)}</small></div><strong class="money">${money(o.price)} so‘m</strong>${pill(o)}</div>`).join("") : empty("Hozircha buyurtmalar yo‘q", "Yangi buyurtma qo‘shishdan boshlang.");
  $("#secondary-view").innerHTML = `<div class="panel welcome-card"><div><h2>Xayrli kun, ishlar qalay?</h2><p>Bugun ${due.length} ta ochiq buyurtma sizni kutmoqda. Barchasi nazorat ostida.</p></div><button class="save-button" id="overview-new">${icon("plus")}Yangi buyurtma</button></div><div class="overview-grid"><div class="panel overview-list"><h3>Bugungi vazifalar</h3>${list(due)}</div><div class="panel overview-list"><h3>So‘nggi buyurtmalar</h3>${list(recent)}</div></div>`;
  $("#overview-new").onclick = () => { resetForm();navigate("buyurtmalar");setTimeout(()=>$("#customer-name").focus(),60); };
}

hydrateIcons();
$("#customer-form").addEventListener("submit", async e => {
  e.preventDefault();
  if (!e.currentTarget.reportValidity()) return;
  const button = $("#customer-save"); button.disabled = true;
  $("#customer-form-error").hidden = true;
  try {
    const id = editingCustomer;
    await api(id ? `/api/customers/${id}/` : "/api/customers/", id ? "PUT" : "POST", {name:$("#new-customer-name").value,phone:$("#new-customer-phone").value});
    if (id && state.editing) resetForm();
    customerSearch = "";
    await loadData(); $("#customer-dialog").close(); toast(id ? "Mijoz ma’lumotlari yangilandi" : "Mijoz muvaffaqiyatli qo‘shildi");
  } catch(error) {
    $("#customer-form-error").textContent = error.message; $("#customer-form-error").hidden = false;
  } finally { button.disabled = false; }
});
$("#customer-delete-confirm").addEventListener("click", async () => {
  if (!deletingCustomer) return;
  const button = $("#customer-delete-confirm"); button.disabled = true;
  try {
    await api(`/api/customers/${deletingCustomer}/`, "DELETE");
    const editedOrder = state.orders.find(o => o.id === state.editing);
    if (editedOrder?.customer_id === deletingCustomer) resetForm();
    $("#customer-delete-dialog").close(); deletingCustomer = null;
    await loadData(); toast("Mijoz ro‘yxatdan o‘chirildi");
  } catch(error) {toast(error.message, true);} finally {button.disabled = false;}
});
window.addEventListener("hashchange", () => { const page=location.hash.slice(1); state.page=["umumiy","buyurtmalar","taqvim","mijozlar","hisobot"].includes(page)?page:"buyurtmalar"; if(state.loaded)renderPage(); });
state.page = ["umumiy","buyurtmalar","taqvim","mijozlar","hisobot"].includes(location.hash.slice(1)) ? location.hash.slice(1) : "buyurtmalar";
$("#order-form").addEventListener("submit", async e => {
  e.preventDefault(); const form=e.currentTarget;
  if (!form.reportValidity()) return;
  const button=$("#save-button"); button.disabled=true;
  const data=new FormData(form); const id=state.editing;
  const payload={name:data.get("name"),phone:data.get("phone"),service_name:data.get("service_name"),service_icon:data.get("service_icon"),price:Number(data.get("price")),deadline:`${data.get("date")}T${data.get("time")}`,status:data.get("status"),note:data.get("note")};
  $("#form-error").hidden=true;
  if (!id) payload.amount_paid = Number(data.get("amount_paid"));
  try {
    await api(id?`/api/orders/${id}/`:"/api/orders/",id?"PUT":"POST",payload);
    resetForm(); Object.assign(state,{tab:"active",search:"",status:"",service:"",dateOnly:false,pagination:1});
    await loadData(); toast(id?"O‘zgarishlar saqlandi":"Yangi buyurtma muvaffaqiyatli qo‘shildi");
  } catch(error) { $("#form-error").textContent=error.message;$("#form-error").hidden=false; }
  finally {button.disabled=false;}
});
$("#service-icon-picker").addEventListener("change",e=>{if(e.target.matches('input[name=service_icon]'))$("#service-icon").innerHTML=icon(e.target.value);});
$("#customer-name").addEventListener("change",e=>{const c=state.customers.find(c=>c.name.toLocaleLowerCase()===e.target.value.toLocaleLowerCase());if(c)$("#customer-phone").value=c.phone;});
$("#cancel-edit").addEventListener("click",resetForm);
$("#order-search").addEventListener("input",e=>{state.search=e.target.value;state.pagination=1;renderOrders();});
$("#global-search").addEventListener("input",e=>{state.search=e.target.value;state.pagination=1;state.tab="all";navigate("buyurtmalar");renderOrders();});
$("#status-filter").addEventListener("change",e=>{state.status=e.target.value;if(state.status==="completed")state.tab="all";state.pagination=1;renderOrders();});
$("#service-filter").addEventListener("change",e=>{state.service=e.target.value;state.pagination=1;renderOrders();});
$$('[data-tab]').forEach(tab => tab.addEventListener("click", () => {
  state.tab = tab.dataset.tab;
  state.pagination = 1;
  state.dateOnly = false;
  if (state.tab === "completed" || (state.tab !== "all" && state.status === "completed")) {
    state.status = "";
  }
  renderOrders();
}));
$("#sort-deadline").addEventListener("click",()=>{state.sort*=-1;$("#sort-deadline").innerHTML=`Muddat ${icon(state.sort===1?"arrow-up":"arrow-down")}`;renderOrders();});
$("#page-prev").onclick = () => goToOrderPage(state.pagination - 1);
$("#page-next").onclick = () => goToOrderPage(state.pagination + 1);
$("#page-last").onclick = () => goToOrderPage(Math.max(1, Math.ceil(filteredOrders().length / state.pageSize)));
$("#page-numbers").addEventListener("click", e => {
  const button = e.target.closest("[data-order-page]");
  if (button) goToOrderPage(Number(button.dataset.orderPage));
});
$("#page-jump-form").addEventListener("submit", e => {
  e.preventDefault();
  if ($("#page-jump-form").reportValidity()) goToOrderPage(Number($("#page-jump").value));
});
$("#show-upcoming").onclick=()=>{clearFilters();state.tab="future";renderOrders();$(".orders-panel").scrollIntoView({behavior:"smooth",block:"start"});};
$$('[data-stat]').forEach(el=>el.addEventListener("click",()=>{
  if(el.dataset.stat==="revenue"){navigate("hisobot");return;}
  Object.assign(state,{tab:"all",search:"",status:"",service:"",dateOnly:false,pagination:1});
  if(el.dataset.stat==="today")state.dateOnly=true;else state.status=el.dataset.stat;
  navigate("buyurtmalar");renderOrders();
}));
$("#confirm-cancel").onclick=()=>$("#confirm-dialog").close();
$("#confirm-delete").onclick=async()=>{
  if(!pendingDelete)return; const button=$("#confirm-delete");button.disabled=true;
  try{await api(`/api/orders/${pendingDelete}/`,"DELETE");if(state.editing===pendingDelete)resetForm();$("#confirm-dialog").close();await loadData();toast("Buyurtma o‘chirildi");}
  catch(error){toast(error.message,true);}finally{button.disabled=false;pendingDelete=null;}
};
$("#notifications-toggle").onclick=()=>{const panel=$("#notifications");panel.hidden=!panel.hidden;$("#notifications-toggle").setAttribute("aria-expanded",String(!panel.hidden));$("#profile").hidden=true;$("#profile-toggle").setAttribute("aria-expanded","false");};
$("#profile-toggle").onclick=()=>{const panel=$("#profile");panel.hidden=!panel.hidden;$("#profile-toggle").setAttribute("aria-expanded",String(!panel.hidden));$("#notifications").hidden=true;$("#notifications-toggle").setAttribute("aria-expanded","false");};
document.addEventListener("click",e=>{
  const edit=e.target.closest("[data-edit]"); if(edit){editOrder(edit.dataset.edit);$("#notifications").hidden=true;$("#notifications-toggle").setAttribute("aria-expanded","false");}
  const pay=e.target.closest("[data-pay]"); if(pay){closeRowMenu();openPayment(pay.dataset.pay);}
  const complete=e.target.closest("[data-complete]");if(complete){closeRowMenu();changeOrderStatus(complete.dataset.complete,"completed");}
  const del=e.target.closest("[data-delete]");if(del)requestDelete(del.dataset.delete);
  const menu=e.target.closest("[data-menu]");if(menu)showRowMenu(menu);else if(!e.target.closest(".row-action-menu"))closeRowMenu();
  const closeDialog=e.target.closest("[data-close-dialog]");if(closeDialog)document.getElementById(closeDialog.dataset.closeDialog).close();
  const historyEdit=e.target.closest("[data-history-edit]");if(historyEdit){$("#customer-history-dialog").close();editOrder(historyEdit.dataset.historyEdit);}
  const customer=e.target.closest("[data-customer]");if(customer&&!e.target.closest("a"))showCustomerHistory(customer.dataset.customer);
  const customerEdit=e.target.closest("[data-customer-edit]");if(customerEdit)openCustomerForm(customerEdit.dataset.customerEdit);
  const customerDelete=e.target.closest("[data-customer-delete]");if(customerDelete)requestCustomerDelete(customerDelete.dataset.customerDelete);
  if(!e.target.closest(".popover-anchor")){$("#notifications").hidden=true;$("#profile").hidden=true;$("#notifications-toggle").setAttribute("aria-expanded","false");$("#profile-toggle").setAttribute("aria-expanded","false");}
});
document.addEventListener("keydown",e=>{
  if((e.key==="Enter"||e.key===" ")&&e.target.matches("[data-customer][role=button]")){e.preventDefault();showCustomerHistory(e.target.dataset.customer);}
  if(e.key==="Escape"){closeRowMenu();$("#notifications").hidden=true;$("#profile").hidden=true;$("#profile-toggle").setAttribute("aria-expanded","false");$("#notifications-toggle").setAttribute("aria-expanded","false");}
  if((e.key==="Enter"||e.key===" ")&&e.target.matches("[data-edit][role=button]")){e.preventDefault();editOrder(e.target.dataset.edit);}
  if(e.key==="/"&&!e.target.matches("input,textarea,select")){e.preventDefault();navigate("buyurtmalar");$(window.innerWidth<560?"#order-search":"#global-search").focus();}
});
window.addEventListener("resize",closeRowMenu);window.addEventListener("scroll",closeRowMenu,true);
loadData(true).catch(error=>{
  $("#orders-body").innerHTML=`<tr><td colspan="7">${empty("Ma’lumotlarni yuklab bo‘lmadi",error.message)}<button class="subtle-button" id="retry-load" style="margin:0 auto 20px;display:flex">Qayta yuklash</button></td></tr>`;
  $("#pagination-label").textContent="Ulanish xatosi";
  $("#retry-load").onclick=()=>location.reload();
  toast("Server bilan aloqa o‘rnatilmadi",true);
});

$("#orders-body").addEventListener("change", e => {
  const select = e.target.closest("[data-status-order]");
  if (select) changeOrderStatus(select.dataset.statusOrder, select.value);
});

$("#pay-remaining").addEventListener("click", () => {
  const o = state.orders.find(o => o.id === paymentOrder);
  if (o) $("#payment-amount").value = o.balance;
});
$("#payment-form").addEventListener("submit", async e => {
  e.preventDefault(); if (!e.currentTarget.reportValidity() || !paymentOrder) return;
  const button = $("#payment-submit"); button.disabled = true;
  $("#payment-error").hidden = true;
  try {
    await api(`/api/orders/${paymentOrder}/payments/`, "POST", {amount:Number($("#payment-amount").value),request_id:paymentRequest});
    await loadData();
    openPayment(paymentOrder);
    if (state.editing === paymentOrder) $("#initial-payment").value = state.orders.find(o=>o.id===paymentOrder).amount_paid;
    toast("To‘lov saqlandi");
  } catch(error) { $("#payment-error").textContent = error.message; $("#payment-error").hidden = false; }
  finally {button.disabled = false;}
});
