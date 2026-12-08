/* KADRAN — hesaplama araçları
   Fiyat göstermek için doğrulanmış birim maliyet parametreleri gerekir.
   Parametreler tanımlanana kadar araçlar yalnızca miktar/kapsam üretir ve teklif talebine dönüştürür. */
(function () {
  "use strict";
  var d = document, EN = d.documentElement.lang === "en";
  function $(id) { return d.getElementById(id); }
  function num(id, def) { var v = parseFloat(String(($(id) || {}).value || "").replace(",", ".")); return isFinite(v) ? v : def; }
  function fmt(n, dec) { return (Math.round(n * Math.pow(10, dec)) / Math.pow(10, dec)).toLocaleString(EN ? "en-GB" : "tr-TR", { minimumFractionDigits: dec, maximumFractionDigits: dec }); }
  function save(text) { try { sessionStorage.setItem("kd_calc", text); } catch (e) {} }
  function track(ev, p) { if (window.kadranTrack) window.kadranTrack(ev, p || {}); }

  /* ================= IROKO DECKING ================= */
  var dk = $("deck-calc");
  if (dk) {
    var DENSITY = 640; // kg/m³, iroko hava kurusu ortalama değer (kaynağa göre ~ 600–690)
    function deck() {
      var A = Math.max(0, num("d-area", 0)), t = num("d-th", 21), w = num("d-w", 140), g = num("d-gap", 6),
          waste = num("d-waste", 10) / 100, sp = num("d-sp", 40), sub = $("d-sub").checked,
          js = ($("d-js").value || "45x70").split("x"), fix = $("d-fix").value, oil = $("d-oil").checked;
      var cover = w / (w + g);
      var boardM3 = A * cover * (t / 1000) * (1 + waste);
      var boardLm = A / ((w + g) / 1000) * (1 + waste);
      var jLm = sub ? A / (sp / 100) * (1 + waste) : 0;
      var jM3 = jLm * (js[0] / 1000) * (js[1] / 1000);
      var crossings = A * (1000 / (w + g)) * (100 / sp);
      var fasteners = Math.ceil(crossings * (fix === "vida" ? 2 : 1) * 1.05);
      var oilL = oil ? A * 2 / 15 : 0;
      var kg = (boardM3 + jM3) * DENSITY;
      $("r-m3").textContent = fmt(boardM3, 2);
      $("r-lm").textContent = fmt(boardLm, 0) + " m";
      $("r-jlm").textContent = sub ? fmt(jLm, 0) + " m" : "—";
      $("r-jm3").textContent = sub ? fmt(jM3, 2) + " m³" : "—";
      $("r-tot").textContent = fmt(boardM3 + jM3, 2) + " m³";
      $("r-fix").textContent = fmt(fasteners, 0) + (EN ? " pcs" : " adet");
      $("r-oil").textContent = oil ? fmt(oilL, 1) + " L" : "—";
      $("r-kg").textContent = "~" + fmt(kg, 0) + " kg";
      var lines = [
        (EN ? "IROKO DECKING CALCULATOR" : "IROKO DECKING HESAPLAYICI"),
        (EN ? "Area: " : "Alan: ") + fmt(A, 1) + " m²",
        (EN ? "Board: " : "Deck tahtası: ") + t + " x " + w + " mm, " + (EN ? "gap " : "derz ") + g + " mm, " + (EN ? "waste " : "fire %") + Math.round(waste * 100),
        (EN ? "Board volume: " : "Deck hacmi: ") + fmt(boardM3, 2) + " m³ (" + fmt(boardLm, 0) + " mt)",
        sub ? (EN ? "Joists: " : "Alt konstrüksiyon: ") + js.join("x") + " mm @" + sp + " cm → " + fmt(jLm, 0) + " mt / " + fmt(jM3, 2) + " m³" : (EN ? "Joists: not included" : "Alt konstrüksiyon: dahil değil"),
        (EN ? "Fixing: " : "Montaj: ") + (fix === "vida" ? (EN ? "visible stainless screws" : "görünür paslanmaz vida") : (EN ? "hidden clips" : "gizli klips")) + " ≈ " + fasteners,
        oil ? (EN ? "Protective oil (2 coats): ~" : "Koruyucu yağ (2 kat): ~") + fmt(oilL, 1) + " L" : "",
        (EN ? "Installation requested: " : "Montaj talebi: ") + ($("d-inst").checked ? (EN ? "yes" : "evet") : (EN ? "no" : "hayır"))
      ].filter(Boolean).join("\n");
      dk.dataset.summary = lines;
    }
    dk.addEventListener("input", deck); dk.addEventListener("change", deck); deck();
    $("deck-send").addEventListener("click", function () { save(dk.dataset.summary); track("calculator_to_quote", { tool: "iroko_decking" }); });
  }

  /* ================= OTEL RENOVASYON KAPSAM / MALİYET ================= */
  var rc = $("reno-calc");
  if (rc) {
    var P = window.KADRAN_COST_PARAMS || null; // doğrulanmış parametre dosyası yoksa fiyat gösterilmez
    function reno() {
      var rooms = Math.max(0, num("rc-rooms", 0)), m2 = Math.max(0, num("rc-m2", 0)), star = $("rc-star").value,
          seg = $("rc-seg").value, scope = $("rc-scope").value, loc = $("rc-loc").value, date = $("rc-date").value;
      var parts = []; d.querySelectorAll("#reno-calc input[name=rc-part]:checked").forEach(function (c) { parts.push(c.value); });
      var roomArea = rooms * m2;
      $("rc-r-area").textContent = roomArea ? fmt(roomArea, 0) + " m²" : "—";
      $("rc-r-bath").textContent = parts.indexOf("banyo") > -1 && rooms ? fmt(rooms, 0) + (EN ? " units" : " adet") : "—";
      $("rc-r-parts").textContent = parts.length ? parts.length + (EN ? " items" : " kalem") : "—";
      var price = $("rc-price"), note = $("rc-note");
      if (P && P[seg] && rooms) {
        var min = 0, max = 0;
        parts.forEach(function (p) { var r = P[seg][p]; if (r) { min += r[0] * (p === "dis" || p === "lobi" ? 1 : rooms); max += r[1] * (p === "dis" || p === "lobi" ? 1 : rooms); } });
        price.hidden = false; price.querySelector(".big").textContent = fmt(min / 1e6, 1) + "–" + fmt(max / 1e6, 1) + (EN ? "m TRY" : " mn TL");
        note.textContent = EN ? "Indicative range based on verified parameters, excluding VAT. A site survey is required for a binding offer." : "Doğrulanmış parametrelere dayalı, KDV hariç ön aralıktır. Bağlayıcı teklif için yerinde keşif gerekir.";
      } else {
        price.hidden = true;
        note.textContent = EN ? "We do not publish a price range until our unit-cost parameters are verified for your region and segment. Send this scope and we will prepare a survey and quotation." : "Bölgenize ve segmentinize göre doğrulanmış birim maliyet parametreleri olmadan fiyat aralığı göstermiyoruz. Bu kapsamı gönderin; keşif ve teklif sürecini başlatalım.";
      }
      var L = function (tr, en) { return EN ? en : tr; };
      rc.dataset.summary = [
        L("OTEL RENOVASYON KAPSAM ÖZETİ", "HOTEL RENOVATION SCOPE SUMMARY"),
        L("Konum: ", "Location: ") + (loc || "-"), L("Kategori: ", "Category: ") + star,
        L("Oda sayısı: ", "Rooms: ") + rooms + " / " + L("ort. oda: ", "avg room: ") + m2 + " m² (" + L("toplam ", "total ") + fmt(roomArea, 0) + " m²)",
        L("Kapsam: ", "Scope: ") + scope + " / " + L("Segment: ", "Segment: ") + seg,
        L("Kalemler: ", "Items: ") + (parts.join(", ") || "-"),
        L("Hedef tamamlanma: ", "Target completion: ") + (date || "-")
      ].join("\n");
    }
    rc.addEventListener("input", reno); rc.addEventListener("change", reno); reno();
    $("reno-send").addEventListener("click", function () { save(rc.dataset.summary); track("calculator_to_quote", { tool: "hotel_renovation" }); });
  }

  /* ================= OTEL MOBİLYASI TEKLİF ARACI ================= */
  var fc = $("ffe-calc");
  if (fc) {
    function ffe() {
      var cats = [], total = 0;
      fc.querySelectorAll("tr[data-cat]").forEach(function (tr) {
        var n = parseInt(tr.querySelector("input").value, 10) || 0; if (n > 0) { cats.push(tr.getAttribute("data-label") + ": " + n); total += n; }
      });
      var rows = [], body = $("ffe-out");
      body.innerHTML = "";
      fc.querySelectorAll("input[name=ffe-item]:checked").forEach(function (c) {
        var per = parseFloat(c.getAttribute("data-per")) || 1, q = Math.ceil(total * per);
        rows.push(c.getAttribute("data-label") + ": " + q);
        var tr = d.createElement("tr"); tr.innerHTML = "<td></td><td></td>"; tr.children[0].textContent = c.getAttribute("data-label"); tr.children[1].textContent = q; body.appendChild(tr);
      });
      var extra = ($("ffe-custom").value || "").trim();
      $("ffe-total").textContent = total;
      $("ffe-lines").textContent = rows.length;
      fc.dataset.summary = [(EN ? "HOTEL FURNITURE (FF&E) REQUEST" : "OTEL MOBİLYASI (FF&E) TALEBİ"),
        (EN ? "Rooms: " : "Odalar: ") + (cats.join(", ") || "-") + " → " + total,
        (EN ? "Item quantities:" : "Kalem miktarları:")].concat(rows.map(function (r) { return " - " + r; }))
        .concat(extra ? [(EN ? "Custom production: " : "Özel üretim: ") + extra] : []).join("\n");
    }
    fc.addEventListener("input", ffe); fc.addEventListener("change", ffe); ffe();
    $("ffe-send").addEventListener("click", function () { save(fc.dataset.summary); track("calculator_to_quote", { tool: "hotel_ffe" }); });
  }
})();
