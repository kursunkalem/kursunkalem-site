/* Kurşun Kalem · telefon menüsü. Bütün sayfalar bu dosyayı kullanır; bağlantı eklemek için EK listesini düzenleyin. */
(function () {
  var nav = document.querySelector(".nav"), cta = nav && nav.querySelector(".nav-cta"), links = nav && nav.querySelector(".links");
  if (!cta || !links) return;
  var EK = [["kesfet.html", "Keşfet: neler var?"], ["yariyil-kampi.html", "Yarıyıl LGS Kampı"], ["ogretmen.html", "Öğretmenler için"]];
  if (new Date() < new Date(2026, 11, 27)) EK.unshift(["lgs-yol-haritasi.html", "26 Aralık LGS buluşması"]);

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
