/* KADRAN — Hizmet Bölgeleri araması (81 il, tüm ilçeler, turizm bölgeleri) */
(function () {
  "use strict";
  var q = document.getElementById("loc-q"), sel = document.getElementById("loc-svc"), out = document.getElementById("loc-res");
  if (!q || !out) return;
  var LOCS = null, SVC = null;
  function norm(s) {
    return (s || "").toLocaleLowerCase("tr").replace(/[çğıöşüâî]/g, function (c) { return { "ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ş": "s", "ü": "u", "â": "a", "î": "i" }[c]; });
  }
  function load() {
    if (LOCS) return Promise.resolve();
    return Promise.all([fetch("/veri/lokasyonlar.json?v=" + (q.getAttribute("data-v") || "")).then(function (r) { return r.json(); }),
                        fetch("/veri/bolge-hizmet.json?v=" + (q.getAttribute("data-v") || "")).then(function (r) { return r.json(); })])
      .then(function (d) { LOCS = d[0]; SVC = d[1]; LOCS.forEach(function (x) { x.k = norm(x.n + " " + x.il); }); SVC.forEach(function (x) { x.k = norm(x.n + " " + x.il); }); });
  }
  function li(href, title, meta) {
    var l = document.createElement("li"), a = document.createElement("a");
    a.href = href; a.textContent = title;
    var m = document.createElement("span"); m.textContent = meta; a.appendChild(m);
    l.appendChild(a); return l;
  }
  function run() {
    var t = norm(q.value.trim()), s = sel ? sel.value : "";
    out.innerHTML = "";
    if (t.length < 2 && !s) return;
    load().then(function () {
      out.innerHTML = "";
      var n = 0;
      if (s) {
        SVC.filter(function (x) { return x.s === s && (!t || x.k.indexOf(t) > -1); }).slice(0, 40).forEach(function (x) { out.appendChild(li(x.u, x.n, x.il)); n++; });
      } else {
        var hits = LOCS.filter(function (x) { return x.k.indexOf(t) > -1; });
        var pre = function (x) { return norm(x.n).indexOf(t) === 0 ? 1 : 0; };
        hits.sort(function (a, b) { return pre(b) - pre(a) || (b.u ? 1 : 0) - (a.u ? 1 : 0) || b.s - a.s; });
        var seen = {}; hits = hits.filter(function (x) { var k = x.n + "|" + x.u; if (seen[k]) return false; seen[k] = 1; return true; });
        hits.slice(0, 30).forEach(function (x) {
          var type = x.t === "il" ? "İl" : x.t === "ilce" ? "İlçe · " + x.il : "Bölge · " + x.il;
          var href = x.u || "/teklif-al/?lokasyon=" + encodeURIComponent(x.t === "il" ? x.n : x.n + ", " + x.il);
          out.appendChild(li(href, x.n, type + (x.u ? " · bölge sayfası" : " · teklif formu"))); n++;
        });
      }
      if (!n) { var e = document.createElement("li"); e.className = "none"; e.textContent = "Sonuç bulunamadı. Lokasyonu teklif formunda yazabilirsiniz."; out.appendChild(e); }
    }).catch(function () { var e = document.createElement("li"); e.className = "none"; e.textContent = "Liste yüklenemedi; lütfen teklif formunu kullanın."; out.appendChild(e); });
  }
  var tm; q.addEventListener("input", function () { clearTimeout(tm); tm = setTimeout(run, 120); });
  if (sel) sel.addEventListener("change", run);
})();
