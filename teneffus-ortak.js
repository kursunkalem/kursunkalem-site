/* Kurşun Kalem Teneffüs · ortak araçlar: ses, konfeti, yıldız kaydı, rozetler */
(function () {
  "use strict";
  var OYUNLAR = {
    "denklem": { ad: "Denklem Terazisi", max: 45 },
    "ek": { ad: "Ek Ustası", max: 48 },
    "zaman": { ad: "Zaman Şeridi", max: 9 },
    "devre": { ad: "Devre Kur", max: 27 },
    "ingilizce": { ad: "Word Hunt", max: 24 },
    "din": { ad: "Kavram Kartları", max: 27 },
    "kesir": { ad: "Kesir Pizzacısı", max: 27 },
    "besin": { ad: "Besin Zinciri", max: 18 },
    "yazim": { ad: "Yazım Dedektifi", max: 9 },
    "raf": { ad: "İnkılap Rafları", max: 9 },
    "zekat": { ad: "Zekât mı, Sadaka mı?", max: 9 },
    "harf": { ad: "Letter Mix", max: 9 },
    "karekok": { ad: "Karekök Rampası", max: 9 },
    "mevsim": { ad: "Mevsim Yörüngesi", max: 9 }
  };
  var ROZETLER = [
    { id: "ilk", ad: "İlk Teneffüs", ikon: "🔔", sart: function (t) { return t.toplam >= 1; } },
    { id: "y25", ad: "Çalışkan Kalem", ikon: "✏️", sart: function (t) { return t.toplam >= 25; } },
    { id: "y75", ad: "Dolma Kalem", ikon: "🖋️", sart: function (t) { return t.toplam >= 75; } },
    { id: "y150", ad: "Altın Uçlu", ikon: "🏆", sart: function (t) { return t.toplam >= 150; } },
    { id: "uc", ad: "Üç Ders Kaşifi", ikon: "🧭", sart: function (t) { return t.oynanan >= 3; } },
    { id: "hepsi", ad: "Teneffüs Ustası", ikon: "🌟", sart: function (t) { return t.oynanan >= 6; } },
    { id: "efsane", ad: "Teneffüs Efsanesi", ikon: "👑", sart: function (t) { return t.oynanan >= 14; } }
  ];
  function oku(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function yaz(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function toplamlar() {
    var t = { toplam: 0, oynanan: 0, oyun: {} };
    Object.keys(OYUNLAR).forEach(function (id) {
      var k = oku("kk-" + id), y = k && typeof k.yildiz === "number" ? k.yildiz : 0;
      t.oyun[id] = y; t.toplam += y; if (y > 0) t.oynanan++;
    });
    return t;
  }
  function rozetler() { return (oku("kk-rozet") || []); }
  /* yıldızı kaydeder; yeni kazanılan rozetleri döndürür */
  function yildizKaydet(oyun, anahtar, y) {
    var k = oku("kk-" + oyun) || { yildiz: 0, kayit: {} };
    k.kayit = k.kayit || {};
    var eski = k.kayit[anahtar] || 0;
    if (y > eski) { k.yildiz = (k.yildiz || 0) + (y - eski); k.kayit[anahtar] = y; yaz("kk-" + oyun, k); }
    var t = toplamlar(), var_ = rozetler(), yeni = [];
    ROZETLER.forEach(function (r) { if (var_.indexOf(r.id) < 0 && r.sart(t)) { var_.push(r.id); yeni.push(r); } });
    if (yeni.length) yaz("kk-rozet", var_);
    return { oyunYildiz: k.yildiz, toplam: t.toplam, yeniRozet: yeni };
  }
  function oyunYildiz(oyun) { var k = oku("kk-" + oyun); return k && k.yildiz ? k.yildiz : 0; }

  /* ses: Web Audio ile kısa tonlar, kapatılabilir */
  var ctx = null, acik = oku("kk-ses"); if (acik === null) acik = true;
  function ton(f, t0, d, tip, v) {
    var o = ctx.createOscillator(), g = ctx.createGain();
    o.type = tip || "sine"; o.frequency.value = f; g.gain.setValueAtTime(0, ctx.currentTime + t0);
    g.gain.linearRampToValueAtTime(v || .18, ctx.currentTime + t0 + .01);
    g.gain.exponentialRampToValueAtTime(.0001, ctx.currentTime + t0 + d);
    o.connect(g); g.connect(ctx.destination); o.start(ctx.currentTime + t0); o.stop(ctx.currentTime + t0 + d + .02);
  }
  function ses(tur) {
    if (!acik) return;
    try { ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return; }
    if (tur === "dogru") { ton(660, 0, .12, "triangle"); ton(990, .08, .16, "triangle"); }
    else if (tur === "yanlis") { ton(220, 0, .18, "sawtooth", .08); ton(180, .1, .2, "sawtooth", .07); }
    else if (tur === "kazan") { [523, 659, 784, 1047].forEach(function (f, i) { ton(f, i * .1, .22, "triangle"); }); }
    else if (tur === "tik") { ton(1200, 0, .05, "square", .05); }
  }
  function sesDugmesi() {
    var yer = document.querySelector(".ust .sag"); if (!yer) return;
    var b = document.createElement("button"); b.type = "button"; b.className = "ses-btn";
    function ciz() { b.textContent = acik ? "🔊" : "🔇"; b.setAttribute("aria-label", acik ? "Sesi kapat" : "Sesi aç"); }
    b.addEventListener("click", function () { acik = !acik; yaz("kk-ses", acik); ciz(); if (acik) ses("tik"); });
    ciz(); yer.insertBefore(b, yer.firstChild);
  }

  function konfeti(kap) {
    kap = kap || document.querySelector(".sahne"); if (!kap) return;
    var c = document.createElement("canvas"); c.className = "tn-konfeti"; kap.appendChild(c);
    c.width = kap.clientWidth; c.height = kap.clientHeight; var x = c.getContext("2d");
    var R = ["#FACC15", "#1D4ED8", "#16A34A", "#F97316", "#EC4899", "#7C3AED"], P = [];
    for (var i = 0; i < 110; i++) P.push({ x: c.width / 2 + (Math.random() - .5) * 120, y: c.height * .35, vx: (Math.random() - .5) * 12, vy: -Math.random() * 11 - 3, r: Math.random() * 6 + 3, c: R[i % R.length], a: Math.random() * 6 });
    var t = 0;
    (function f() {
      x.clearRect(0, 0, c.width, c.height);
      P.forEach(function (p) { p.x += p.vx; p.y += p.vy; p.vy += .35; p.a += .2; x.save(); x.translate(p.x, p.y); x.rotate(p.a); x.fillStyle = p.c; x.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2); x.restore(); });
      if (++t < 110) requestAnimationFrame(f); else c.remove();
    })();
  }
  function rozetHTML(yeni) {
    return yeni.map(function (r) { return '<div class="rozet-yeni">' + r.ikon + " Yeni rozet: <b>" + r.ad + "</b></div>"; }).join("");
  }
  function karistir(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function zipla(el) { if (!el) return; el.classList.remove("zipla"); void el.offsetWidth; el.classList.add("zipla"); }
  function titret(el) { if (!el) return; el.classList.remove("titre"); void el.offsetWidth; el.classList.add("titre"); }

  window.TN = { OYUNLAR: OYUNLAR, ROZETLER: ROZETLER, toplamlar: toplamlar, rozetler: rozetler, yildizKaydet: yildizKaydet, oyunYildiz: oyunYildiz,
    ses: ses, konfeti: konfeti, rozetHTML: rozetHTML, karistir: karistir, zipla: zipla, titret: titret };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", sesDugmesi); else sesDugmesi();
})();
