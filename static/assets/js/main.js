/* KADRAN — site davranışları (bağımlılıksız) */
(function () {
  "use strict";
  var C = window.KADRAN_CONFIG || {};
  var d = document;
  d.documentElement.classList.remove("no-js");
  var LANG = d.documentElement.lang || "tr";
  var EN = LANG === "en";

  function store(kind) { try { return window[kind]; } catch (e) { return null; } }
  var LS = store("localStorage"), SS = store("sessionStorage");
  function get(s, k) { try { return s ? s.getItem(k) : null; } catch (e) { return null; } }
  function set(s, k, v) { try { s && s.setItem(k, v); } catch (e) {} }

  window.dataLayer = window.dataLayer || [];
  function track(event, params) { var o = { event: event }; for (var k in params || {}) o[k] = params[k]; window.dataLayer.push(o); }
  window.kadranTrack = track;

  /* ---------- menü ---------- */
  var burger = d.querySelector(".burger"), nav = d.getElementById("nav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = !nav.classList.contains("open");
      nav.classList.toggle("open", open);
      d.body.classList.toggle("nav-open", open);
      burger.setAttribute("aria-expanded", String(open));
    });
  }
  d.querySelectorAll(".dd").forEach(function (dd) {
    var t = dd.querySelector(".dd-t");
    t.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = dd.getAttribute("data-open") !== "true";
      d.querySelectorAll(".dd").forEach(function (o) { o.setAttribute("data-open", "false"); o.querySelector(".dd-t").setAttribute("aria-expanded", "false"); });
      dd.setAttribute("data-open", String(open)); t.setAttribute("aria-expanded", String(open));
    });
  });
  d.addEventListener("click", function (e) { if (!e.target.closest(".dd")) d.querySelectorAll(".dd").forEach(function (o) { o.setAttribute("data-open", "false"); }); });
  d.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      d.querySelectorAll(".dd").forEach(function (o) { o.setAttribute("data-open", "false"); });
      if (nav && nav.classList.contains("open")) burger.click();
    }
  });

  /* ---------- iletişim butonları (config'e göre) ---------- */
  d.querySelectorAll("[data-phone]").forEach(function (el) {
    if (!C.PHONE) { el.remove(); return; }
    el.href = "tel:" + C.PHONE.replace(/\s/g, ""); if (el.hasAttribute("data-show")) el.textContent = C.PHONE;
  });
  d.querySelectorAll("[data-wa]").forEach(function (el) {
    if (!C.WHATSAPP) { el.remove(); return; }
    el.href = "https://wa.me/" + C.WHATSAPP + "?text=" + encodeURIComponent(EN ? "Hello, I would like information about a project." : "Merhaba, bir proje hakkında bilgi almak istiyorum.");
  });
  d.addEventListener("click", function (e) {
    var a = e.target.closest("a"); if (!a) return;
    var h = a.getAttribute("href") || "";
    if (h.indexOf("tel:") === 0) track("phone_click", { link_url: h, page_path: location.pathname });
    else if (h.indexOf("wa.me") > -1) track("whatsapp_click", { page_path: location.pathname });
    else if (h.indexOf("mailto:") === 0) track("email_click", { page_path: location.pathname });
  });

  /* ---------- reveal ---------- */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }); }, { rootMargin: "0px 0px -8% 0px" });
    d.querySelectorAll(".rv").forEach(function (el) { io.observe(el); });
  } else d.querySelectorAll(".rv").forEach(function (el) { el.classList.add("in"); });

  /* ---------- UTM / kaynak yakalama ---------- */
  var KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "gbraid", "wbraid", "fbclid"];
  var qs = new URLSearchParams(location.search), touch = {};
  KEYS.forEach(function (k) { if (qs.get(k)) touch[k] = qs.get(k).slice(0, 200); });
  if (Object.keys(touch).length) {
    touch.landing_page = location.pathname; touch.referrer = d.referrer.slice(0, 300);
    set(SS, "kd_last", JSON.stringify(touch));
    if (!get(LS, "kd_first")) set(LS, "kd_first", JSON.stringify(touch));
  } else if (!get(SS, "kd_last")) {
    set(SS, "kd_last", JSON.stringify({ landing_page: location.pathname, referrer: d.referrer.slice(0, 300) }));
  }
  function attribution() {
    var last = {}, first = {};
    try { last = JSON.parse(get(SS, "kd_last") || "{}"); } catch (e) {}
    try { first = JSON.parse(get(LS, "kd_first") || "{}"); } catch (e) {}
    return { last: last, first: first };
  }
  function fillHidden(form) {
    var a = attribution();
    KEYS.concat(["landing_page", "referrer"]).forEach(function (k) {
      var el = form.querySelector('input[name="' + k + '"]'); if (el) el.value = a.last[k] || a.first[k] || "";
    });
    var ft = form.querySelector('input[name="first_touch"]'); if (ft) ft.value = JSON.stringify(a.first).slice(0, 500);
    var pg = form.querySelector('input[name="form_page"]'); if (pg) pg.value = location.pathname;
  }

  /* ---------- referans numarası ---------- */
  function refNo() {
    var t = new Date(), p = function (n) { return String(n).padStart(2, "0"); };
    var chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789", r = "";
    var buf = new Uint32Array(4); (window.crypto || window.msCrypto).getRandomValues(buf);
    for (var i = 0; i < 4; i++) r += chars[buf[i] % chars.length];
    return "KDR-" + String(t.getFullYear()).slice(2) + p(t.getMonth() + 1) + p(t.getDate()) + "-" + r;
  }

  /* ---------- form doğrulama ---------- */
  var MSG = EN ? { req: "This field is required.", email: "Enter a valid email address.", tel: "Enter a valid phone number.", file: "Files must total 8 MB or less.", consent: "Please confirm the privacy notice." }
               : { req: "Bu alan zorunludur.", email: "Geçerli bir e-posta adresi girin.", tel: "Geçerli bir telefon numarası girin.", file: "Dosyaların toplam boyutu 8 MB'ı geçmemelidir.", consent: "Lütfen aydınlatma metnini onaylayın." };
  function fieldErr(el, msg) {
    var f = el.closest(".fld") || el.parentElement; el.setAttribute("aria-invalid", msg ? "true" : "false");
    var m = f.querySelector(".err-msg");
    if (!m) { m = d.createElement("span"); m.className = "err-msg"; m.id = (el.id || el.name) + "-err"; f.appendChild(m); el.setAttribute("aria-describedby", m.id); }
    m.textContent = msg || ""; f.classList.toggle("has-err", !!msg);
  }
  function validate(scope) {
    var ok = true, first = null;
    scope.querySelectorAll("input,select,textarea").forEach(function (el) {
      if (el.type === "hidden" || el.closest(".hp") || el.disabled) return;
      var v = (el.value || "").trim(), msg = "";
      if (el.type === "checkbox") { if (el.required && !el.checked) msg = el.name === "kvkk" ? MSG.consent : MSG.req; }
      else if (el.required && !v) msg = MSG.req;
      else if (v && el.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) msg = MSG.email;
      else if (v && el.type === "tel" && v.replace(/[^\d]/g, "").length < 10) msg = MSG.tel;
      fieldErr(el, msg); if (msg) { ok = false; if (!first) first = el; }
    });
    var files = scope.querySelectorAll('input[type=file]'), total = 0;
    files.forEach(function (f) { if (f.files) for (var i = 0; i < f.files.length; i++) total += f.files[i].size; });
    if (files.length && total > 8 * 1024 * 1024) { fieldErr(files[0], MSG.file); ok = false; first = first || files[0]; }
    if (first) first.focus();
    return ok;
  }
  d.addEventListener("input", function (e) { if (e.target.getAttribute("aria-invalid") === "true") fieldErr(e.target, ""); });

  function isQualified(form) {
    var q = C.QUALIFIED_LEAD || {}, rooms = parseInt((form.querySelector('[name="oda_sayisi"]') || {}).value, 10) || 0;
    var budget = (form.querySelector('[name="butce"]') || {}).value || "";
    return rooms >= (q.minRooms || 20) || (q.budgets || []).indexOf(budget) > -1;
  }

  d.querySelectorAll("form[data-netlify]").forEach(function (form) {
    fillHidden(form);
    // hesaplayıcıdan gelen özet
    var sum = get(SS, "kd_calc");
    var calcEl = form.querySelector('[name="hesaplayici_ozeti"]');
    if (sum && calcEl) {
      calcEl.value = sum;
      var desc = form.querySelector('[name="proje_aciklamasi"],[name="mesaj"]');
      var box = form.querySelector(".calc-note");
      if (box) { box.hidden = false; box.querySelector("pre").textContent = sum; }
    }
    // URL ile ön seçim (?hizmet=…)
    var pre = qs.get("hizmet") || form.getAttribute("data-service");
    if (pre) {
      form.querySelectorAll('input[name="hizmetler[]"]').forEach(function (c) { if (c.value === pre) c.checked = true; });
      var sel = form.querySelector('select[name="proje_turu"]'); if (sel && qs.get("tur")) sel.value = qs.get("tur");
      var svc = form.querySelector('input[name="ilgili_hizmet"]'); if (svc) svc.value = pre;
    }
    // URL ile lokasyon ön seçimi (?lokasyon=…) — hizmet bölgesi sayfalarından gelir
    var loc = qs.get("lokasyon");
    if (loc) {
      loc = loc.slice(0, 120);
      var city = form.querySelector('input[name="sehir"]'); if (city && !city.value) city.value = loc;
      var lh = form.querySelector('input[name="lokasyon"]'); if (lh && !lh.value) lh.value = loc;
    }

    var steps = form.querySelectorAll(".ms-step"), bar = form.querySelectorAll(".ms-bar li"), cur = 0;
    function show(i) {
      steps.forEach(function (s, j) { s.classList.toggle("active", j === i); });
      bar.forEach(function (b, j) { if (j === i) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); b.classList.toggle("done", j < i); });
      cur = i; var h = steps[i].querySelector("h2"); if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
      form.scrollIntoView({ behavior: "smooth", block: "start" });
      track("quote_form_step", { step: i + 1, form_name: form.name });
    }
    form.querySelectorAll("[data-next]").forEach(function (b) { b.addEventListener("click", function () { if (validate(steps[cur])) show(cur + 1); }); });
    form.querySelectorAll("[data-prev]").forEach(function (b) { b.addEventListener("click", function () { show(cur - 1); }); });

    form.addEventListener("submit", function (e) {
      if (!validate(form)) { e.preventDefault(); if (steps.length) { for (var i = 0; i < steps.length; i++) if (steps[i].querySelector('[aria-invalid="true"]')) { show(i); break; } } return; }
      var ref = refNo(), rf = form.querySelector('[name="referans_no"]'); if (rf) rf.value = ref;
      set(SS, "kd_ref", ref);
      var hasFile = false; form.querySelectorAll("input[type=file]").forEach(function (f) { if (f.files && f.files.length) hasFile = true; });
      var payload = { form_name: form.name, reference: ref, lang: LANG, project_type: (form.querySelector('[name="proje_turu"]') || {}).value || "" };
      track("generate_lead", payload);
      if (hasFile) track("lead_with_files", payload);
      if (isQualified(form)) track("qualified_lead", payload);
      if (window.fbq) window.fbq("track", "Lead", { content_category: payload.project_type });
      set(SS, "kd_calc", "");
      var btn = form.querySelector('[type=submit]'); if (btn) { btn.disabled = true; btn.textContent = EN ? "Sending…" : "Gönderiliyor…"; }
    });
  });

  /* teşekkür sayfası */
  var refOut = d.getElementById("ref-out");
  if (refOut) { var r = get(SS, "kd_ref"); if (r) refOut.textContent = r; else refOut.parentElement.hidden = true; }

  /* ---------- portföy filtresi ---------- */
  var fb = d.querySelectorAll(".filters button");
  fb.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-f");
      fb.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      d.querySelectorAll(".pf-item").forEach(function (it) { it.hidden = f !== "all" && (it.getAttribute("data-cat") || "").split(" ").indexOf(f) === -1; });
    });
  });

  /* ---------- çerez onayı + Consent Mode v2 ---------- */
  var ck = d.getElementById("ck");
  function gtag() { window.dataLayer.push(arguments); }
  function apply(c) {
    gtag("consent", "update", {
      analytics_storage: c.analytics ? "granted" : "denied",
      ad_storage: c.marketing ? "granted" : "denied",
      ad_user_data: c.marketing ? "granted" : "denied",
      ad_personalization: c.marketing ? "granted" : "denied"
    });
    if (c.marketing && C.META_PIXEL_ID && !window.fbq) loadPixel(C.META_PIXEL_ID);
  }
  function saveConsent(c) { c.ts = Date.now(); set(LS, "kd_consent", JSON.stringify(c)); apply(c); if (ck) ck.classList.remove("show"); d.body.classList.remove("ck-open"); track("consent_update", c); }
  var saved = null; try { saved = JSON.parse(get(LS, "kd_consent") || "null"); } catch (e) {}
  if (saved) apply(saved); else if (ck) { ck.classList.add("show"); d.body.classList.add("ck-open"); }
  if (ck) {
    ck.querySelector("[data-ck=all]").addEventListener("click", function () { saveConsent({ analytics: true, marketing: true }); });
    ck.querySelector("[data-ck=none]").addEventListener("click", function () { saveConsent({ analytics: false, marketing: false }); });
    ck.querySelector("[data-ck=prefs]").addEventListener("click", function () {
      if (!ck.classList.contains("prefs")) { ck.classList.add("prefs"); this.textContent = EN ? "Save choices" : "Seçimi kaydet"; return; }
      saveConsent({ analytics: d.getElementById("ck-a").checked, marketing: d.getElementById("ck-m").checked });
    });
  }
  d.querySelectorAll("[data-open-consent]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); if (ck) { ck.classList.add("show", "prefs"); } }); });

  function loadPixel(id) {
    !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, d, "script", "https://connect.facebook.net/en_US/fbevents.js");
    window.fbq("init", id); window.fbq("track", "PageView");
  }
})();
