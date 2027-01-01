/* Market artık "Diji Kantin" (bütün sayfalardaki bağlantı yazıları) */
(function () {
  var re = /^\s*(Kurşun Kalem )?Market\s*$/;
  [].forEach.call(document.querySelectorAll('a[href*="market.html"]'), function (a) {
    if (a.children.length === 0 && re.test(a.textContent)) a.textContent = "Diji Kantin";
  });
})();
/* Üst menüye "Günün Sorusu" bağlantısı (bütün sayfalar; telefon menüsüne de geçer) */
(function () {
  var links = document.querySelector(".nav .links");
  if (!links || links.querySelector('a[href*="gunun-sorusu"]')) return;
  var a = document.createElement("a"); a.href = "gunun-sorusu.html"; a.className = "nav-gs"; a.textContent = "🔥 Günün Sorusu";
  if ((location.pathname.split("/").pop() || "") === "gunun-sorusu.html") a.setAttribute("aria-current", "page");
  var st = document.createElement("style");
  st.textContent = ".nav .links a.nav-gs{font-weight:700;color:#EA580C}html[data-theme=dark] .nav .links a.nav-gs{color:#FDBA74}@media(min-width:961px) and (max-width:1260px){.nav .brand span{display:none}}@media(min-width:1261px) and (max-width:1440px){.nav .links{gap:.95rem;font-size:.86rem}}";
  document.head.appendChild(st);
  links.insertBefore(a, links.firstChild);
  // yer açmak için uzun etiketi kısalt
  [].forEach.call(links.querySelectorAll('a[href="dene.html"]'), function (x) { if (x.textContent.trim() === "Ücretsiz Seviye Testi") x.textContent = "Seviye Testi"; });
})();

/* Üst menüye "Yanlış Müzesi" bağlantısı (bütün sayfalar; telefon menüsüne de geçer) */
(function () {
  var links = document.querySelector(".nav .links");
  if (!links) return;
  var a = links.querySelector('a.nav-ym, a[href*="yanlis-muzesi"]');
  if (!a) {
    a = document.createElement("a"); a.className = "nav-ym"; a.textContent = "Yanlış Müzesi";
    var once = links.querySelector('a[href="dene.html"]');
    links.insertBefore(a, once || null);
  }
  a.href = "yanlis-muzesi.html";
  if ((location.pathname.split("/").pop() || "") === "yanlis-muzesi.html") a.setAttribute("aria-current", "page");
  var st = document.createElement("style");
  st.textContent = ".nav .links a.nav-ym{display:inline-flex;font-weight:700;color:#B45309}html[data-theme=dark] .nav .links a.nav-ym{color:#FCD34D}@media(min-width:961px) and (max-width:1440px){.nav .links{gap:.8rem;font-size:.84rem}}@media(min-width:961px) and (max-width:1180px){.nav .nav-cta .btn.ghost{display:none}}";
  document.head.appendChild(st);
})();

/* Üst menüye "Kalemdaş" (birebir özel ders) bağlantısı (Koçluk'un yanına; bütün sayfalar, telefon menüsü dahil) */
(function () {
  var links = document.querySelector(".nav .links");
  if (!links || links.querySelector('a[href*="ozel-ders"]')) return;
  var a = document.createElement("a"); a.href = "ozel-ders.html"; a.textContent = "Kalemdaş"; a.title = "Kalemdaş · Birebir özel ders";
  if ((location.pathname.split("/").pop() || "") === "ozel-ders.html") a.setAttribute("aria-current", "page");
  var k = links.querySelector('a[href="kocluk.html"]');
  if (k && k.nextSibling) links.insertBefore(a, k.nextSibling); else links.appendChild(a);
})();

/* Üst menüye "Teneffüs" (eğitici oyunlar) bağlantısı (Diji Kantin'in yanına; bütün sayfalar, telefon menüsü dahil) */
(function () {
  var links = document.querySelector(".nav .links");
  if (!links || links.querySelector('a[href*="teneffus"]')) return;
  var a = document.createElement("a"); a.href = "teneffus.html"; a.textContent = "Teneffüs"; a.title = "Teneffüs · Eğitici oyunlar";
  var sayfa = location.pathname.split("/").pop() || "";
  if (sayfa === "teneffus.html" || /^(denklem-terazisi|ek-ustasi|zaman-seridi|devre-kur|word-hunt|kavram-kartlari|kesir-pizzacisi|besin-zinciri|yazim-dedektifi|inkilap-raflari|zekat-sadaka|letter-mix|karekok-rampasi|mevsim-yorungesi)\.html$/.test(sayfa)) a.setAttribute("aria-current", "page");
  var k = links.querySelector('a[href*="market"]');
  if (k && k.nextSibling) links.insertBefore(a, k.nextSibling); else links.appendChild(a);
})();

/* Üst menüye "Araçlar" (çalışma planı, hata defteri, etüt masası, ders anlatımları) bağlantısı (Teneffüs'ün yanına; bütün sayfalar, telefon menüsü dahil) */
(function () {
  var links = document.querySelector(".nav .links");
  if (!links || links.querySelector('a[href*="araclar"]')) return;
  var a = document.createElement("a"); a.href = "index.html#araclar"; a.textContent = "Araçlar"; a.title = "Araçlar · Çalışma planı, hata defteri, etüt masası, ders anlatımları";
  var sayfa = location.pathname.split("/").pop() || "";
  if (/^(calisma-plani|hata-defteri|etut-masasi|ders)\.html$/.test(sayfa)) a.setAttribute("aria-current", "page");
  var k = links.querySelector('a[href*="teneffus"]');
  if (k && k.nextSibling) links.insertBefore(a, k.nextSibling); else links.appendChild(a);
})();

/* "Hakkımızda" sekmesi "Günün Sorusu"nun hemen arkasında dursun (bütün sayfalar; telefon menüsüne de geçer) */
(function () {
  var links = document.querySelector(".nav .links"); if (!links) return;
  var hk = links.querySelector('a[href*="hakkimizda"]'), gs = links.querySelector('a[href*="gunun-sorusu"]');
  if (hk && gs && gs.nextSibling !== hk) gs.parentNode.insertBefore(hk, gs.nextSibling);
})();

/* Kurşun Kalem · telefon menüsü. Bütün sayfalar bu dosyayı kullanır; bağlantı eklemek için EK listesini düzenleyin. */
(function () {
  var nav = document.querySelector(".nav"), cta = nav && nav.querySelector(".nav-cta"), links = nav && nav.querySelector(".links");
  if (!cta || !links) return;
  var EK = [["kesfet.html", "Keşfet: neler var?"], ["yariyil-kampi.html", "Yarıyıl LGS Kampı"], ["ogretmen.html", "Öğretmenler için"]];

  var st = document.createElement("style");
  st.textContent =
    ".mn-btn,.mn-p{display:none}" +
    "@media(max-width:960px){" +
    ".mn-btn{display:grid;place-items:center;width:46px;height:46px;flex:none;padding:0;border:1px solid #E2E8F0;border-radius:12px;background:#fff;color:#0F172A;cursor:pointer}" +
    ".mn-btn svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round}.mn-btn .kap,.mn-btn[aria-expanded=true] .ac{display:none}.mn-btn[aria-expanded=true] .kap{display:block}" +
    ".mn-p{position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid #E2E8F0;box-shadow:0 30px 40px -24px rgba(15,23,42,.45);max-height:calc(100vh - 68px);max-height:calc(100dvh - 68px);overflow:auto;overscroll-behavior:contain}.mn-p.acik{display:block}" +
    ".mn-p ul{list-style:none;margin:0 auto;padding:.4rem 1.5rem 1rem;max-width:1160px}.mn-p li+li{border-top:1px solid #EEF2F7}" +
    ".mn-p li a{display:flex;align-items:center;min-height:52px;font-size:1.08rem;font-weight:600;color:#0F172A;text-decoration:none}.mn-p li a[aria-current]{color:#1D4ED8;font-weight:800}" +
    ".mn-alt{display:flex;gap:10px;align-items:center;padding-top:1rem}.mn-alt .btn{flex:1;min-height:50px}" +
    "html[data-theme=dark] .mn-btn{background:#131D33;border-color:#26324D;color:#F1F5F9}html[data-theme=dark] .mn-p{background:#0F1830;border-color:#26324D}html[data-theme=dark] .mn-p li+li{border-color:#26324D}html[data-theme=dark] .mn-p li a{color:#F1F5F9}html[data-theme=dark] .mn-p li a[aria-current]{color:#93C5FD}" +
    ".mn-btn:focus-visible,.mn-p a:focus-visible{outline:3px solid #FACC15;outline-offset:2px}}" +
    ".mn-acik .wa-float,.mn-acik .cx-alt{display:none!important}@media(max-width:520px){.nav-in{gap:.7rem}}";
  document.head.appendChild(st);

  var b = document.createElement("button");
  b.type = "button"; b.className = "mn-btn"; b.setAttribute("aria-label", "Menü"); b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-controls", "mnPanel");
  b.innerHTML = '<svg class="ac" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="kap" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  cta.appendChild(b);

  var p = document.createElement("div"), ul = document.createElement("ul"), gor = {}, burasi = location.pathname.split("/").pop() || "index.html";
  p.className = "mn-p"; p.id = "mnPanel";
  function ekle(href, ad) {
    if (gor[href]) return; gor[href] = 1;
    var li = document.createElement("li"), a = document.createElement("a");
    a.href = href; a.textContent = ad; if (href === burasi) a.setAttribute("aria-current", "page");
    li.appendChild(a); ul.appendChild(li);
  }
  [].forEach.call(links.querySelectorAll("a"), function (a) { ekle(a.getAttribute("href"), a.textContent.trim()); });
  EK.forEach(function (e) { ekle(e[0], e[1]); });
  var alt = document.createElement("li"); alt.className = "mn-alt"; alt.style.border = 0;
  alt.innerHTML = '<a class="btn ghost" style="justify-content:center" href="/uygulama.html?baslat=giris">Giriş Yap</a>';
  ul.appendChild(alt); p.appendChild(ul); nav.appendChild(p);

  // Dar ekranda gece modu düğmesi menünün içine taşınır, başlık sıkışmaz
  var tema = cta.querySelector(".tema-btn"), dar = window.matchMedia("(max-width:520px)");
  function yer() { if (tema) dar.matches ? alt.appendChild(tema) : cta.insertBefore(tema, cta.firstChild); }
  yer(); dar.addEventListener ? dar.addEventListener("change", yer) : dar.addListener(yer);

  function ac(v) { p.classList.toggle("acik", v); b.setAttribute("aria-expanded", v); document.documentElement.classList.toggle("mn-acik", v); }
  b.addEventListener("click", function () { ac(!p.classList.contains("acik")); });
  p.addEventListener("click", function (e) { if (e.target.closest("a")) ac(false); });
  document.addEventListener("click", function (e) { if (!nav.contains(e.target)) ac(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && p.classList.contains("acik")) { ac(false); b.focus(); } });
})();

/* Kurşun Kalem · tarihe göre değişen duyuru bandı. Bütün sayfalarda en üstte görünür; tarihler Türkiye saatiyle.
   Metni değiştirmek için DONEM listesini düzenleyin. Bir dönemin "atla" listesindeki sayfalarda bant gösterilmez. */
(function () {
  var T = function (s) { return new Date(s + "T00:00:00+03:00"); };
  var simdi = new Date(), burasi = location.pathname.split("/").pop() || "index.html";
  function gun(h) { return Math.ceil((T(h) - simdi) / 864e5); }
  var DONEM = [
    { id: "erken", bitis: "2027-01-05", rozet: "SON GÜNLER", link: "/index.html#kamplar", dugme: "Yerini ayırt →",
      atla: ["yariyil-kampi.html", "yariyil-tyt-kampi.html"],
      uz: "Yarıyıl LGS ve TYT Kampları · 2.490 ₺ erken kayıt fiyatı 4 Ocak’ta bitiyor",
      kisa: "Kamp erken kayıt ·",
      sayac: function () { var g = gun("2027-01-05"); return g <= 1 ? "<b>son gün!</b>" : "son <b>" + g + "</b> gün"; } },
    { id: "acilis", bitis: "2027-01-08", rozet: "AÇILDIK", link: "/fiyatlar.html", dugme: "Fırsatı gör →",
      atla: [],
      uz: "Kurşun Kalem Dijital Okul açıldı · Yıllık Paket açılışa özel 3.200 ₺ yerine 1.996 ₺",
      kisa: "Açıldık! Yıllık Paket 1.996 ₺ ·",
      sayac: function () { return "28 Şubat’a kadar"; } },
    { id: "kamp", bitis: "2027-01-25", rozet: "KAMP", link: "/index.html#kamplar", dugme: "Yerini ayırt →",
      atla: ["yariyil-kampi.html", "yariyil-tyt-kampi.html"],
      uz: "Yarıyıl LGS ve TYT Kampları 25 Ocak’ta başlıyor · 20 kişilik kontenjan",
      kisa: "Yarıyıl kampları ·",
      sayac: function () { var g = gun("2027-01-25"); return g <= 1 ? "<b>yarın</b> başlıyor" : "<b>" + g + "</b> gün kaldı"; } }
  ];
  var d = null;
  for (var i = 0; i < DONEM.length; i++) if (simdi < T(DONEM[i].bitis) && (!DONEM[i].bas || simdi >= T(DONEM[i].bas))) { d = DONEM[i]; break; }

  var eski = document.getElementById("duyuru");
  // Duyuru bandı kapatıldı (25 Aralık 2026). Yeniden açmak için bu iki satırı silin.
  if (eski) eski.hidden = true;
  if (true) return;
  if (!d) { // Kamp başladıysa sayfalardaki eski kamp duyurusu kaldırılır
    var ba = eski && eski.querySelector('a[href*="yariyil-kampi"]');
    if (ba) eski.hidden = true;
    return;
  }
  if (d.atla.indexOf(burasi) > -1) { if (eski) eski.hidden = true; return; }

  var b = eski;
  if (!b) {
    var nav = document.querySelector("header.nav");
    if (!nav || nav.parentNode !== document.body) return;
    b = document.createElement("div"); b.className = "duyuru"; b.id = "duyuru";
    b.setAttribute("role", "region"); b.setAttribute("aria-label", "Duyuru");
    document.body.insertBefore(b, nav);
  }
  b.innerHTML = '<div class="wrap duyuru-in"><span class="duyuru-rozet"></span><span class="duyuru-txt"><b class="uz"></b><b class="kisa"></b> <span class="duyuru-sayac"></span></span><a class="duyuru-btn"></a><button type="button" class="duyuru-x" aria-label="Duyuruyu kapat">×</button></div>';
  b.querySelector(".duyuru-rozet").textContent = d.rozet;
  b.querySelector(".uz").textContent = d.uz;
  b.querySelector(".kisa").textContent = d.kisa;
  b.querySelector(".duyuru-sayac").innerHTML = d.sayac();
  var a = b.querySelector(".duyuru-btn"); a.href = d.link; a.textContent = d.dugme;
  var anahtar = "duyuru-" + d.id;
  b.hidden = false;
  try { if (sessionStorage.getItem(anahtar) === "1") b.hidden = true; } catch (e) {}
  b.querySelector(".duyuru-x").addEventListener("click", function () { b.hidden = true; try { sessionStorage.setItem(anahtar, "1"); } catch (e) {} });
})();

/* Ziyaretçi sayacı (GoatCounter, çerezsiz). Kapalı: açmak için SAYAC'a goatcounter.com'da aldığınız adı yazın, ör. "kursunkalem".
   Açılınca sayfa görüntülemeleri ve WhatsApp düğmesi tıklamaları sayılır. Açmadan önce çerez politikasındaki cümleyi güncelleyin. */
(function () {
  var SAYAC = "";
  if (!SAYAC) return;
  var s = document.createElement("script");
  s.async = true; s.src = "https://gc.zgo.at/count.js";
  s.setAttribute("data-goatcounter", "https://" + SAYAC + ".goatcounter.com/count");
  document.head.appendChild(s);
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="wa.me"]');
    if (!a || !window.goatcounter || !window.goatcounter.count) return;
    var sayfa = location.pathname.split("/").pop() || "index.html";
    window.goatcounter.count({ path: "whatsapp/" + sayfa.replace(".html", ""), title: "WhatsApp tıklaması", event: true });
  });
})();

/* Alt bilgideki "Keşfedin" listesine Günün LGS Sorusu bağlantısı (bütün sayfalar) */
(function () {
  var k = document.querySelector(".foot-kesfet");
  if (!k || k.querySelector('a[href*="gunun-sorusu"]')) return;
  var a = document.createElement("a"); a.href = "gunun-sorusu.html"; a.textContent = "Günün LGS Sorusu";
  var ilk = k.querySelector("a");
  if (ilk) { k.insertBefore(a, ilk); k.insertBefore(document.createTextNode(" · "), ilk); } else k.appendChild(a);
})();

/* Alt bilgide "Yarıyıl LGS Kampı"nın yanına TYT kampı bağlantısı */
(function () {
  var k = document.querySelector(".foot-kesfet");
  if (!k || k.querySelector('a[href*="yariyil-tyt-kampi"]')) return;
  var l = k.querySelector('a[href*="yariyil-kampi"]');
  var a = document.createElement("a"); a.href = "yariyil-tyt-kampi.html"; a.textContent = "Yarıyıl TYT Kampı";
  if (l) { l.parentNode.insertBefore(a, l.nextSibling); l.parentNode.insertBefore(document.createTextNode(" · "), a); } else k.appendChild(a);
})();




/* Alt bilgide "Bizi sosyal medyada takip edin" (bütün sayfalar). Hesap adresini değiştirmek için HESAP'ı düzenleyin. */
(function () {
  var HESAP = {
    tiktok: "https://www.tiktok.com/@kursunkalemdijitalokul",
    youtube: "https://www.youtube.com/@kursunkalemdijitalokul",
    instagram: "https://www.instagram.com/kursunkalemdijitalokul/"
  };
  var yer = document.querySelector(".foot .foot-top > div:first-child");
  if (!yer || document.querySelector(".sm-takip")) return;
  var IK = {
    tiktok: ["TikTok", "#0F172A", '<path fill="#25F4EE" d="M15.2 3h-2.9v11.6a2.5 2.5 0 1 1-2.5-2.5c.27 0 .53.04.78.12V9.3a5.4 5.4 0 1 0 4.62 5.3V8.7a7 7 0 0 0 4.1 1.3V7.1a4.1 4.1 0 0 1-4.1-4.1z" transform="translate(-.7 -.6)"/><path fill="#FE2C55" d="M15.2 3h-2.9v11.6a2.5 2.5 0 1 1-2.5-2.5c.27 0 .53.04.78.12V9.3a5.4 5.4 0 1 0 4.62 5.3V8.7a7 7 0 0 0 4.1 1.3V7.1a4.1 4.1 0 0 1-4.1-4.1z" transform="translate(.7 .6)"/><path fill="#fff" d="M15.2 3h-2.9v11.6a2.5 2.5 0 1 1-2.5-2.5c.27 0 .53.04.78.12V9.3a5.4 5.4 0 1 0 4.62 5.3V8.7a7 7 0 0 0 4.1 1.3V7.1a4.1 4.1 0 0 1-4.1-4.1z"/>'],
    youtube: ["YouTube", "#FF0000", '<rect x="2.5" y="5.5" width="19" height="13" rx="4" fill="#fff"/><path d="M10.2 9v6l5-3z" fill="#FF0000"/>'],
    instagram: ["Instagram", "linear-gradient(45deg,#F58529,#DD2A7B 50%,#8134AF 80%,#515BD4)", '<rect x="4" y="4" width="16" height="16" rx="4.8" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="3.8" fill="none" stroke="#fff" stroke-width="2"/><circle cx="16.9" cy="7.1" r="1.2" fill="#fff"/>']
  };
  var d = document.createElement("div"); d.className = "sm-takip";
  var h = '<b>Bizi sosyal medyada takip edin</b><div class="sm-ik">';
  ["tiktok", "youtube", "instagram"].forEach(function (k) {
    if (!HESAP[k]) return;
    h += '<a href="' + HESAP[k] + '" target="_blank" rel="noopener" style="--b:' + IK[k][1] + '" aria-label="' + IK[k][0] + '"><span class="sm-y"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">' + IK[k][2] + '</svg></span>' + IK[k][0] + '</a>';
  });
  d.innerHTML = h + "</div>"; yer.appendChild(d);
  var st = document.createElement("style");
  st.textContent = ".sm-takip{margin-top:1.1rem}.sm-takip>b{display:block;font-size:.95rem;margin-bottom:.6rem}" +
    ".sm-ik{display:flex;flex-wrap:wrap;gap:.55rem}" +
    ".sm-ik a{display:inline-flex;align-items:center;gap:.5rem;padding:.38rem .9rem .38rem .38rem;border-radius:999px;background:#fff;border:1.5px solid #E2E8F0;color:#0F172A;font-weight:700;font-size:.9rem;text-decoration:none;transition:transform .2s,box-shadow .2s,border-color .2s}" +
    ".sm-ik a:hover{transform:translateY(-2px);box-shadow:0 8px 18px -10px rgba(15,23,42,.45);border-color:#CBD5E1}" +
    ".sm-y{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--b)}" +
    "html[data-theme=dark] .sm-ik a{background:#1E293B;border-color:#334155;color:#F1F5F9}" +
    "@media (prefers-reduced-motion:reduce){.sm-ik a{transition:none}}";
  document.head.appendChild(st);
})();

/* Renkli menü: her sekmeye renk + simge, üzerine gelince kalem çizgisi, bulunulan sayfa fosforlu */
(function () {
  var links = document.querySelector(".nav .links"); if (!links) return;
  var R = [
    ["gunun-sorusu", "#EA580C", ""],
    ["canli-sinif", "#DC2626", "nokta"],
    ["kocluk", "#2563EB", "🧭"],
    ["ozel-ders", "#7C3AED", "✏️"],
    ["fiyatlar", "#059669", "🏷️"],
    ["market", "#DB2777", "🛍️"],
    ["teneffus", "#CA8A04", "🔔"],
    ["araclar", "#0D9488", "🧰"],
    ["hakkimizda", "#0284C7", "👋"],
    ["yanlis-muzesi", "#D97706", "🏛️"],
    ["dene.html", "#15803D", "🎯"]
  ];
  [].forEach.call(document.querySelectorAll(".nav .links a, .mn-p li a"), function (a) {
    if (a.classList.contains("btn")) return;
    var h = a.getAttribute("href") || "", r = null;
    R.forEach(function (x) { if (h.indexOf(x[0]) > -1) r = x; });
    if (!r) return;
    a.classList.add(a.closest(".mn-p") ? "mn-nv" : "nv"); a.style.setProperty("--c", r[1]);
    if (r[0] === "kocluk" || r[0] === "ozel-ders") a.classList.add("nv-one");
    if (a.classList.contains("mn-nv") && !r[2]) { a.textContent = a.textContent.replace(/^🔥\s*/, ""); r = [r[0], r[1], "🔥"]; }
    if (r[2] && !a.querySelector(".nv-ik")) {
      var i = document.createElement("span"); i.className = "nv-ik" + (r[2] === "nokta" ? " nv-nokta" : ""); i.setAttribute("aria-hidden", "true");
      if (r[2] !== "nokta") i.textContent = r[2];
      a.insertBefore(i, a.firstChild);
    }
  });
  var dalga = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 6' preserveAspectRatio='none'%3E%3Cpath d='M1 4 Q6 1 11 3.5 T21 3.5 T31 3.2 T39 2.5' fill='none' stroke='black' stroke-width='2.2' stroke-linecap='round'/%3E%3C/svg%3E\")";
  var st = document.createElement("style");
  st.textContent =
    ".nav .links a.nv{position:relative;display:inline-flex;align-items:center;gap:.28em;font-weight:600;color:color-mix(in srgb,var(--c) 82%,#0F172A);padding:.35rem .1rem;transition:color .2s,transform .2s}" +
    ".nav .links a.nv:hover{color:var(--c);transform:translateY(-1px)}" +
    ".nav{border-bottom:0!important}.nav:after{content:'';position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,#EA580C,#DC2626,#DB2777,#7C3AED,#2563EB,#0284C7,#059669,#15803D,#D97706);opacity:.85}" +
    ".nav .links a.nv:after{content:'';position:absolute;left:0;right:0;bottom:-2px;height:6px;background:var(--c);-webkit-mask:" + dalga + " center/100% 100% no-repeat;mask:" + dalga + " center/100% 100% no-repeat;clip-path:inset(0 100% 0 0);transition:clip-path .35s ease}" +
    ".nav .links a.nv:hover:after,.nav .links a.nv:focus-visible:after{clip-path:inset(0 0 0 0)}" +
    ".nav .links a.nv[aria-current=page]{color:var(--c);font-weight:800;background:linear-gradient(transparent 58%,color-mix(in srgb,var(--c) 22%,transparent) 58% 92%,transparent 92%)}" +
    ".nav .links a.nv[aria-current=page]:after{clip-path:inset(0 0 0 0)}" +
    ".nv-ik{display:inline-block;font-size:.95em;line-height:1;transition:transform .3s cubic-bezier(.3,1.8,.5,1)}" +
    ".nav .links a.nv:hover .nv-ik{transform:rotate(-14deg) scale(1.25)}" +
    ".nv-nokta{width:.5em;height:.5em;border-radius:50%;background:var(--c);box-shadow:0 0 0 0 color-mix(in srgb,var(--c) 60%,transparent);animation:nvNabiz 1.8s ease-out infinite}" +
    "@keyframes nvNabiz{70%{box-shadow:0 0 0 6px transparent}100%{box-shadow:0 0 0 0 transparent}}" +
    ".nav .links.nv-dar .nv-ik:not(.nv-nokta){display:none}" +
    ".mn-p li a.mn-nv{color:color-mix(in srgb,var(--c) 85%,#0F172A)!important;gap:12px}" +
    ".mn-p li a.mn-nv .nv-ik{width:36px;height:36px;border-radius:11px;display:grid;place-items:center;font-size:1.1rem;background:color-mix(in srgb,var(--c) 13%,#fff);flex:none}" +
    ".mn-p li a.mn-nv .nv-ik.nv-nokta{background:color-mix(in srgb,var(--c) 13%,#fff);box-shadow:none;animation:none;position:relative}.mn-p li a.mn-nv .nv-nokta:after{content:'';width:10px;height:10px;border-radius:50%;background:var(--c);animation:nvNabiz 1.8s ease-out infinite}" +
    ".mn-p li a.mn-nv.nv-one{margin:4px 0;padding:0 .6rem;border-radius:14px;background:color-mix(in srgb,var(--c) 9%,#fff);font-weight:800}" +
    ".mn-p li a.mn-nv[aria-current]{color:var(--c)!important;font-weight:800}" +
    "html[data-theme=dark] .mn-p li a.mn-nv{color:color-mix(in srgb,var(--c) 45%,#fff)!important}html[data-theme=dark] .mn-p li a.mn-nv .nv-ik,html[data-theme=dark] .mn-p li a.mn-nv.nv-one{background:color-mix(in srgb,var(--c) 20%,#0F1830)}" +
    ".nav .links a.nv.nv-one{font-weight:800;color:var(--c);padding:.32rem .7rem;border-radius:999px;background:color-mix(in srgb,var(--c) 11%,#fff);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 35%,transparent);transition:background .2s,color .2s,transform .2s,box-shadow .2s}" +
    ".nav .links a.nv.nv-one:hover{background:var(--c);color:#fff;transform:translateY(-2px) rotate(-1.5deg);box-shadow:0 8px 18px -8px var(--c)}" +
    ".nav .links a.nv.nv-one:after{display:none}" +
    ".nav .links a.nv.nv-one[aria-current=page]{background:var(--c);color:#fff}" +
    ".nav .links.nv-dar a.nv-one .nv-ik{display:inline-block!important}" +
    ".nav .links.nv-sikis a.nv.nv-one{font-weight:800;padding:.3rem .55rem}" +
    ".nav .links.nv-gizle a[href*=\"yanlis-muzesi\"],.nav .links.nv-gizle2 a[href*=\"dene.html\"]{display:none!important}.nav .links.nv-mini{font-size:.76rem!important;gap:.38rem!important}.nav .links.nv-mini a.nv.nv-one{padding:.26rem .45rem}.nav-in.nv-mini{gap:.6rem}.nav-in.nv-mini .nav-cta{gap:.4rem}.nav-in.nv-mini .nav-cta .btn{padding-left:.65rem;padding-right:.65rem;font-size:.82rem}.nav .links.nv-kucuk{font-size:.8rem!important;gap:.5rem!important}" +
    "html[data-theme=dark] .nav .links a.nv.nv-one{background:color-mix(in srgb,var(--c) 22%,#0F172A);color:color-mix(in srgb,var(--c) 40%,#fff)}html[data-theme=dark] .nav .links a.nv.nv-one:hover{background:var(--c);color:#fff}" +
    ".nav .links.nv-sikis{gap:.6rem!important}.nav .links.nv-sikis a.nv{font-weight:500}.nav-in.nv-sikis{gap:.9rem}.nav-in.nv-sikis .nav-cta .btn{padding-left:.8rem;padding-right:.8rem}" +
    ".nav-cta .btn.primary{position:relative;overflow:hidden}" +
    ".nav-cta .btn.primary:after{content:'';position:absolute;top:0;bottom:0;left:-60%;width:40%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent);transform:skewX(-20deg);animation:nvParla 4.5s ease-in-out 2s infinite}" +
    "@keyframes nvParla{0%,70%{left:-60%}100%{left:130%}}" +
    "html[data-theme=dark] .nav .links a.nv{color:color-mix(in srgb,var(--c) 45%,#fff)}html[data-theme=dark] .nav .links a.nv:hover,html[data-theme=dark] .nav .links a.nv[aria-current=page]{color:color-mix(in srgb,var(--c) 55%,#fff)}" +
    "@media (prefers-reduced-motion:reduce){.nv-nokta,.nav-cta .btn.primary:after{animation:none}.nav .links a.nv:after{transition:none}}";
  document.head.appendChild(st);
})();

/* Menü sığmazsa önce marka yazısını, gerekirse simgeleri gizle (yalnızca masaüstünde) */
(function () {
  var links = document.querySelector(".nav .links"); if (!links) return;
  var kap = links.parentElement, ad = document.querySelector(".nav .brand span");
  if (!kap) return;
  function tasiyor() { return kap.scrollWidth > kap.clientWidth + 1; }
  function sigdir() {
    if (ad) ad.style.display = ""; links.classList.remove("nv-dar", "nv-sikis", "nv-gizle", "nv-gizle2", "nv-kucuk", "nv-mini"); kap.classList.remove("nv-sikis", "nv-mini");
    if (innerWidth <= 960) return;
    if (tasiyor() && ad) ad.style.display = "none";
    if (tasiyor()) links.classList.add("nv-dar");
    if (tasiyor()) { links.classList.add("nv-sikis"); kap.classList.add("nv-sikis"); }
    if (tasiyor()) links.classList.add("nv-kucuk");
    if (tasiyor()) { links.classList.add("nv-mini"); kap.classList.add("nv-mini"); }
    if (tasiyor()) links.classList.add("nv-gizle");
    if (tasiyor()) links.classList.add("nv-gizle2");
  }
  sigdir(); addEventListener("resize", sigdir);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(sigdir);
})();

/* Masaüstü menüsü sade kalsın: ikincil bağlantılar "Daha fazla ▾" açılır menüsünde (telefon menüsü değişmez). Listeyi değiştirmek için DAHA'yı düzenleyin. */
(function () {
  var links = document.querySelector(".nav .links"); if (!links || links.querySelector(".nv-daha")) return;
  var DAHA = [["teneffus", "14 eğitici oyun"], ["araclar", "Plan, hata defteri, odak sayacı"], ["hakkimizda", "Kurucularımız ve hikâyemiz"], ["market", "Kurşun Kalem Yayınları"], ["yanlis-muzesi", "Yanlışlardan öğrenmek"], ["dene.html", "6 soruda eksiklerini gör"]];
  var st = document.createElement("style");
  st.textContent = ".nv-daha{position:relative;display:inline-flex}" +
    ".nv-daha>button{display:inline-flex;align-items:center;gap:.3rem;border:0;background:none;font:inherit;font-weight:700;color:#334155;cursor:pointer;padding:.3rem .45rem;border-radius:10px}" +
    ".nv-daha>button:hover,.nv-daha>button[aria-expanded=true]{background:#F1F5F9;color:#0F172A}.nv-daha>button.icinde{color:#1D4ED8}" +
    ".nv-daha>button svg{width:12px;height:12px;transition:transform .2s}.nv-daha>button[aria-expanded=true] svg{transform:rotate(180deg)}" +
    ".nv-daha-p{position:absolute;top:calc(100% + 10px);right:-10px;z-index:60;min-width:290px;background:#fff;border:1px solid #E2E8F0;border-radius:18px;box-shadow:0 24px 50px -18px rgba(15,23,42,.35);padding:.45rem;display:none}" +
    ".nv-daha-p.acik{display:grid}" +
    ".nav .links .nv-daha-p a{display:flex!important;flex-wrap:wrap;align-items:center;gap:.05rem .5rem;font-weight:700!important;padding:.55rem .7rem!important;border-radius:12px;background:none!important;box-shadow:none!important;transform:none!important;color:#0F172A!important;font-size:.92rem!important}" +
    ".nav .links .nv-daha-p a:hover{background:#F8FAFC!important}.nav .links .nv-daha-p a:after{display:none!important}" +
    ".nav .links .nv-daha-p a[aria-current=page]{background:#EFF6FF!important;color:#1D4ED8!important}" +
    ".nv-daha-p small{flex-basis:100%;padding-left:1.75em;font-weight:500;font-size:.78rem;color:#64748B}.nav .links .nv-daha-p a .nv-ik{display:inline-block!important;width:1.25em;text-align:center}" +
    "html[data-theme=dark] .nv-daha-p{background:#0F172A;border-color:#334155}html[data-theme=dark] .nav .links .nv-daha-p a{color:#F1F5F9!important}html[data-theme=dark] .nav .links .nv-daha-p a:hover{background:#1E293B!important}html[data-theme=dark] .nv-daha>button{color:#CBD5E1}html[data-theme=dark] .nv-daha>button:hover{background:#1E293B}";
  document.head.appendChild(st);
  var kutu = document.createElement("div"), b = document.createElement("button"), p = document.createElement("div");
  kutu.className = "nv-daha"; p.className = "nv-daha-p"; p.id = "nvDaha";
  b.type = "button"; b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-controls", "nvDaha");
  b.innerHTML = 'Daha fazla <svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var tasindi = 0;
  DAHA.forEach(function (d) {
    var a = links.querySelector('a[href*="' + d[0] + '"]'); if (!a) return;
    var s = document.createElement("small"); s.textContent = d[1]; a.appendChild(s);
    if (a.getAttribute("aria-current")) b.classList.add("icinde");
    p.appendChild(a); tasindi++;
  });
  if (!tasindi) return;
  kutu.appendChild(b); kutu.appendChild(p); links.appendChild(kutu);
  function ac(v) { p.classList.toggle("acik", v); b.setAttribute("aria-expanded", v); }
  b.addEventListener("click", function (e) { e.stopPropagation(); ac(!p.classList.contains("acik")); });
  document.addEventListener("click", function (e) { if (!kutu.contains(e.target)) ac(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") { ac(false); } });
  p.addEventListener("click", function (e) { if (e.target.closest("a")) ac(false); });
  dispatchEvent(new Event("resize"));
})();

/* Sade, profesyonel menü (__mj8): emojiler yerine çizgi ikonlar, tek tip bağlantı rengi, tek vurgulu düğme. Bu blok en sonda kalmalı. */
(function () {
  var nav = document.querySelector(".nav"); if (!nav) return;
  function y(d) { return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>'; }
  var IK = [
    ["gunun-sorusu", y('<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>')],
    ["canli-sinif", y('<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3"/>')],
    ["kocluk", y('<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>')],
    ["ozel-ders", y('<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6 1.3 0 2.5.4 3.4 1.1"/><path d="m14 20 1-3 4.5-4.5 2 2L17 19z"/>')],
    ["fiyatlar", y('<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.3"/>')],
    ["market", y('<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>')],
    ["teneffus", y('<rect x="2.5" y="7" width="19" height="11" rx="4"/><path d="M7.5 10.5v4M5.5 12.5h4M15 12h.01M18 13.5h.01"/>')],
    ["araclar", y('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>')],
    ["hakkimizda", y('<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>')],
    ["yanlis-muzesi", y('<path d="M3 21h18M4 10h16M12 3 3 8h18z"/><path d="M6 10v8M10 10v8M14 10v8M18 10v8"/>')],
    ["dene.html", y('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>')],
    ["kesfet", y('<path d="m3 7 6-3 6 3 6-3v13l-6 3-6-3-6 3z"/><path d="M9 4v13M15 7v13"/>')],
    ["yariyil-kampi", y('<path d="M3 20 12 4l9 16z"/><path d="M12 20v-6"/>')],
    ["ogretmen", y('<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>')],
    ["ortak-sinav", y('<path d="M9 4h6v3H9z"/><path d="M7 5H5v16h14V5h-2"/><path d="m9 14 2 2 4-4"/>')],
    ["ders.html", y('<circle cx="12" cy="12" r="9"/><path d="m10 8.5 5 3.5-5 3.5z"/>')],
    ["blog", y('<path d="M5 4h10l4 4v12H5z"/><path d="M9 12h6M9 16h4"/>')]
  ];
  var VARS = y('<path d="M5 12h14M13 6l6 6-6 6"/>');
  var EMO = /[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\uFE0F\u200D]/gu;
  function temizle(a) {
    [].forEach.call(a.childNodes, function (n) { if (n.nodeType === 3) n.nodeValue = n.nodeValue.replace(EMO, "").replace(/^\s+/, a.firstChild === n ? "" : " "); });
    [].forEach.call(a.querySelectorAll(".nv-ik"), function (s) { if (!s.classList.contains("nv-nokta")) s.remove(); });
    a.classList.remove("nv-one");
  }
  function ikon(a) {
    if (a.querySelector(".nv-sik")) return;
    var h = a.getAttribute("href") || "", d = VARS, k = "";
    IK.forEach(function (x) { if (h.indexOf(x[0]) > -1 && d === VARS) { d = x[1]; k = x[0]; } });
    var s = document.createElement("span"); s.className = "nv-sik" + (k === "canli-sinif" ? " nv-scanli" : ""); s.innerHTML = d;
    var nk = a.querySelector(".nv-nokta"); if (nk) nk.remove();
    a.insertBefore(s, a.firstChild);
  }
  /* "Ders Anlatımları" üst menüde, Canlı Sınıf'ın önünde (telefon menüsünde de) */
  var links = nav.querySelector(".links"), burasi = location.pathname.split("/").pop() || "";
  if (links && !links.querySelector(':scope > a[href="ders.html"]')) {
    var da = document.createElement("a"); da.href = "ders.html"; da.textContent = "Ders Anlatımları"; da.className = "nv sm-ders";
    if (burasi === "ders.html") {
      da.setAttribute("aria-current", "page");
      [].forEach.call(nav.querySelectorAll('a[href*="araclar"]'), function (x) { x.removeAttribute("aria-current"); });
      var db = nav.querySelector(".nv-daha>button"); if (db) db.classList.remove("icinde");
    }
    var cs = links.querySelector(':scope > a[href*="canli-sinif"]');
    links.insertBefore(da, cs || links.firstChild);
    var mul = nav.querySelector(".mn-p ul");
    if (mul) {
      var li = document.createElement("li"), ma = document.createElement("a"); ma.href = "ders.html"; ma.textContent = "Ders Anlatımları";
      if (burasi === "ders.html") ma.setAttribute("aria-current", "page");
      li.appendChild(ma);
      var mcs = mul.querySelector('a[href*="canli-sinif"]');
      mul.insertBefore(li, mcs ? mcs.parentNode : mul.firstChild);
    }
  }
  /* Ortak yazılı hazırlık sayfası: sınavlar bitene kadar (7 Ocak 2027) menülerde */
  if (Date.now() < Date.parse("2027-01-16T00:00:00+03:00")) {
    var dp = nav.querySelector(".nv-daha-p");
    if (dp && !dp.querySelector('a[href="ortak-sinav.html"]')) {
      var oa = document.createElement("a"); oa.href = "ortak-sinav.html"; oa.textContent = "Yazılıya Hazırlık";
      var os_ = document.createElement("small"); os_.textContent = "7, 8 ve 9. sınıf · örnek sorular ve cevaplar"; oa.appendChild(os_);
      if (burasi === "ortak-sinav.html") { oa.setAttribute("aria-current", "page"); var db2 = nav.querySelector(".nv-daha>button"); if (db2) db2.classList.add("icinde"); }
      dp.insertBefore(oa, dp.firstChild);
    }
    var mul2 = nav.querySelector(".mn-p ul");
    if (mul2 && !mul2.querySelector('a[href="ortak-sinav.html"]')) {
      var li2 = document.createElement("li"), ma2 = document.createElement("a"); ma2.href = "ortak-sinav.html"; ma2.textContent = "Yazılıya Hazırlık (7, 8, 9. sınıf)";
      if (burasi === "ortak-sinav.html") ma2.setAttribute("aria-current", "page");
      li2.appendChild(ma2); var md = mul2.querySelector('a[href="ders.html"]'); mul2.insertBefore(li2, md ? md.parentNode.nextSibling : mul2.firstChild);
    }
  }
  [].forEach.call(nav.querySelectorAll(".links a, .mn-p li a"), function (a) { if (a.classList.contains("btn")) return; temizle(a); });
  [].forEach.call(nav.querySelectorAll(".nv-daha-p a, .mn-p li a"), function (a) { if (!a.classList.contains("btn")) ikon(a); });
  var st = document.createElement("style");
  st.textContent =
    /* çubuk */
    ".nav:after{display:none!important}.nav{border-bottom:1px solid #E5E9F0!important;box-shadow:0 1px 0 rgba(15,23,42,.02)}" +
    "html[data-theme=dark] .nav{border-bottom-color:#23304A!important}" +
    ".nav-cta .btn.primary:after{display:none!important}" +
    /* bağlantılar: tek renk, tek kalınlık */
    ".nav .links a.nv,.nav .links a.nav-gs,.nav .links a.nav-ym,.nav .links>a{color:#334155!important;font-weight:600!important;background:none!important;box-shadow:none!important;transform:none!important;border-radius:0!important;padding:.4rem .1rem!important;white-space:nowrap}" +
    ".nav .links>a:hover,.nav .links a.nv:hover{color:#0F172A!important}" +
    ".nav .links a.nv:after{display:block!important;-webkit-mask:none!important;mask:none!important;height:2px!important;bottom:-3px!important;border-radius:2px;background:#1D4ED8!important}" +
    ".nav .links a.nv[aria-current=page],.nav .links>a[aria-current=page]{color:#1D4ED8!important;font-weight:700!important}" +
    ".nav .links .nv-nokta{width:.42em;height:.42em;background:#DC2626}" +
    "html[data-theme=dark] .nav .links a.nv,html[data-theme=dark] .nav .links>a{color:#CBD5E1!important}html[data-theme=dark] .nav .links>a:hover,html[data-theme=dark] .nav .links a.nv:hover{color:#fff!important}" +
    "html[data-theme=dark] .nav .links a[aria-current=page]{color:#93C5FD!important}html[data-theme=dark] .nav .links a.nv:after{background:#93C5FD!important}" +
    /* Daha fazla */
    ".nv-daha>button{white-space:nowrap;font-weight:600!important;color:#334155;padding:.4rem .5rem}" +
    ".nv-daha-p{min-width:310px;border-radius:14px;padding:.4rem}" +
    ".nav .links .nv-daha-p a{display:grid!important;grid-template-columns:34px 1fr;column-gap:.75rem;align-items:center;padding:.55rem .6rem!important;font-weight:600!important;font-size:.9rem!important;border-radius:10px}" +
    ".nav .links .nv-daha-p a .nv-sik{grid-row:span 2}" +
    ".nv-daha-p small{grid-column:2;padding-left:0!important;margin-top:1px}" +
    /* ikon kutucukları (açılır menü + telefon menüsü) */
    ".nv-sik{display:grid;place-items:center;width:34px;height:34px;border-radius:9px;background:#F1F5F9;color:#334155;flex:none}" +
    ".nv-sik svg{width:18px;height:18px}.nv-sik.nv-scanli{color:#DC2626;background:#FEF2F2}" +
    "a[aria-current] .nv-sik,.nv-daha-p a:hover .nv-sik{background:#EFF6FF;color:#1D4ED8}" +
    "html[data-theme=dark] .nv-sik{background:#1E293B;color:#CBD5E1}html[data-theme=dark] a[aria-current] .nv-sik{background:#1E3A8A;color:#DBEAFE}" +
    /* telefon menüsü */
    ".mn-p li a.mn-nv,.mn-p li a:not(.btn){color:#0F172A!important;font-weight:600!important;gap:12px!important;background:none!important;margin:0!important;padding:0!important}" +
    ".mn-p li a[aria-current]{color:#1D4ED8!important;font-weight:700!important}" +
    "html[data-theme=dark] .mn-p li a.mn-nv,html[data-theme=dark] .mn-p li a{color:#F1F5F9!important}html[data-theme=dark] .mn-p li a[aria-current]{color:#93C5FD!important}" +
    ".mn-p li.mn-alt a{justify-content:center}";
  /* Logonun yanındaki ad: dar masaüstünde de görünsün, iki satırlık kompakt yazı */
  var ad = nav.querySelector(".brand span");
  if (ad && !ad.querySelector("br")) {
    var t = ad.textContent.trim(), i = t.indexOf(" Dijital");
    if (i > 0) ad.innerHTML = t.slice(0, i) + "<br>" + t.slice(i + 1);
  }
  st.textContent += "@media(min-width:961px){.nav .brand span{display:inline-block}}" +
    ".nav .brand span{font-size:.86rem;line-height:1.08;letter-spacing:-.01em;white-space:nowrap}@media(min-width:961px){.nav .links{gap:.75rem!important}.nav .brand{gap:8px}.nav .nav-in{column-gap:16px!important}}@media(min-width:1261px){.nav .links{font-size:.86rem}}" +
    ".nav .brand span br+*,.nav .brand span{font-weight:800}";
  document.head.appendChild(st);
  dispatchEvent(new Event("resize"));
})();

/* Başlık yazı boyutları (geniş ekranda başlık da genişler, yazılar okunaklı boya çıkar) */
(function () {
  var st = document.createElement("style");
  st.textContent =
    "@media(min-width:1280px){html body .nav .nav-in{max-width:1340px;height:74px}html body .nav .links{font-size:16px;gap:.75rem}html body .nav .brand span{font-size:16.5px}html body .nav .nav-cta .btn{font-size:16px}}" +
    "@media(min-width:1400px){html body .nav .nav-in{max-width:1400px}html body .nav .links{font-size:16.5px;gap:1.15rem}html body .nav .brand span{font-size:17.5px}}" +
    "@media(min-width:1181px) and (max-width:1279px){html body .nav .links{font-size:14.5px;gap:.6rem}html body .nav .nav-cta .btn{padding-left:.8rem;padding-right:.8rem}}" +
    "@media(min-width:1100px) and (max-width:1180px){html body .nav .links{font-size:14.5px;gap:.65rem}}";
  document.head.appendChild(st);
})();

/* Alt bilgideki telif yılı her zaman güncel kalsın */
(function () {
  var y = String(new Date().getFullYear());
  [].forEach.call(document.querySelectorAll("footer p, .foot p, .alt-dip p"), function (p) {
    [].forEach.call(p.childNodes, function (n) {
      if (n.nodeType === 3 && /©\s*20\d\d/.test(n.nodeValue)) n.nodeValue = n.nodeValue.replace(/©\s*20\d\d/, "© " + y);
    });
  });
})();

/* Tarayıcının zorla karartmasını önle: site kendi açık/koyu temasını bildirir (Samsung Internet vb.) */
(function () {
  if (!document.querySelector('meta[name="color-scheme"]')) {
    var m = document.createElement("meta"); m.name = "color-scheme"; m.content = "light dark"; document.head.appendChild(m);
  }
  var st = document.createElement("style");
  st.textContent = "html{color-scheme:light}html[data-theme=dark]{color-scheme:dark}";
  document.head.appendChild(st);
})();
