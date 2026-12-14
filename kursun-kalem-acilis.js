/* Kurşun Kalem açılış ekranı — havai fişek + "1 Ocak'ta eğitim hayatımıza başlıyoruz!"
   Kullanım: bu dosyayı sitene yükle ve sayfaya şu satırı ekle:
   <script src="kursun-kalem-acilis.js"></script>
   ya da bu dosyanın içeriğini <script> ... </script> arasına yapıştır. */
(function(){
  var HER_SEFERINDE = true, SURE = 7000;
  var parts = [["1 Ocak'ta", true], [" eğitim hayatımıza başlıyoruz!", false]];
  function basla(){
    try{ if(!HER_SEFERINDE && sessionStorage.getItem('kkIntro')) return; sessionStorage.setItem('kkIntro','1'); }catch(e){}
    var css = document.createElement('style');
    css.textContent =
      '#kk-intro{position:fixed;inset:0;z-index:2147483000;display:grid;place-items:center;text-align:center;cursor:pointer;'+
      'background:radial-gradient(ellipse at 50% 45%,#eef3ff 0%,#c3d2f6 35%,#8aa4e6 75%,#6f88d2 100%);'+
      'font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;transition:opacity .7s,visibility .7s}'+
      '#kk-intro.kk-hide{opacity:0;visibility:hidden}'+
      '#kk-intro canvas{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}'+
      '#kk-intro .kk-box{position:relative;z-index:2;padding:0 6%}'+
      '#kk-intro h1{margin:0;color:#fff;font-weight:800;font-size:clamp(40px,9vw,96px);line-height:1.05;letter-spacing:-.03em;'+
      'text-shadow:0 2px 18px rgba(40,70,160,.35);animation:kkRise .9s cubic-bezier(.2,.8,.2,1) both}'+
      '#kk-intro .kk-sub{margin-top:clamp(12px,2.5vw,24px);min-height:1.4em;color:#1b2a5c;font-weight:600;font-size:clamp(17px,3vw,30px);line-height:1.3}'+
      '#kk-intro .kk-sub b{color:#2747c7;font-weight:800}'+
      '#kk-intro .kk-cur{display:inline-block;width:3px;height:1.05em;margin-left:4px;vertical-align:-.15em;background:#f5c542;border-radius:2px;animation:kkBlink 1s steps(1) infinite}'+
      '#kk-intro .kk-skip{position:absolute;right:18px;bottom:16px;z-index:3;font-size:13px;color:#1b2a5c;opacity:.7}'+
      '@keyframes kkBlink{50%{opacity:0}}@keyframes kkRise{from{opacity:0;transform:translateY(16px)}}';
    document.head.appendChild(css);

    var el = document.createElement('div');
    el.id = 'kk-intro';
    el.innerHTML = '<canvas></canvas><div class="kk-box"><h1>Kurşun Kalem</h1>'+
      '<div class="kk-sub"><span class="kk-typed"></span><span class="kk-cur"></span></div></div>'+
      '<div class="kk-skip">Geçmek için tıkla</div>';
    document.body.appendChild(el);

    var oldOv = document.documentElement.style.overflow;
    document.documentElement.style.overflow = 'hidden';
    var closed = false, raf = null, tt = null;
    function kapat(){
      if(closed) return; closed = true; clearTimeout(tt);
      el.classList.add('kk-hide'); document.documentElement.style.overflow = oldOv;
      setTimeout(function(){ if(raf) cancelAnimationFrame(raf); el.remove(); css.remove(); }, 750);
    }
    el.addEventListener('click', kapat);
    document.addEventListener('keydown', function(e){ if(e.key === 'Escape') kapat(); });
    setTimeout(kapat, SURE);

    var out = el.querySelector('.kk-typed'), pi = 0, ci = 0, node = null;
    (function yaz(){
      tt = setTimeout(function(){
        if(pi >= parts.length) return;
        if(!node){ node = document.createElement(parts[pi][1] ? 'b' : 'span'); out.appendChild(node); }
        node.textContent = parts[pi][0].slice(0, ++ci);
        if(ci >= parts[pi][0].length){ pi++; ci = 0; node = null; }
        yaz();
      }, pi === 0 && ci === 0 ? 1000 : 55 + Math.random()*45);
    })();

    var cv = el.querySelector('canvas'), ctx = cv.getContext('2d');
    var renk = ['#f5c542','#ec5fa6','#2fc79a','#4d8cf5','#ffffff','#ff7a45'];
    var W, H, rk = [], sp = [], start = performance.now(), next = start + 700;
    function boyut(){
      var d = Math.min(window.devicePixelRatio || 1, 2);
      W = cv.clientWidth; H = cv.clientHeight; cv.width = W*d; cv.height = H*d; ctx.setTransform(d,0,0,d,0,0);
    }
    boyut(); window.addEventListener('resize', boyut);
    function at(){
      var tx = W*(.12 + Math.random()*.76), ty = H*(.1 + Math.random()*.32);
      rk.push({x: tx + (Math.random()-.5)*80, y: H + 10, tx: tx, ty: ty, c: renk[Math.floor(Math.random()*renk.length)]});
    }
    function patlat(r){
      var n = 70 + Math.floor(Math.random()*40), b = 1 + Math.random()*.9;
      for(var i = 0; i < n; i++){
        var a = Math.PI*2*i/n + Math.random()*.1, s = (1.6 + Math.random()*2.8)*b;
        sp.push({x:r.x, y:r.y, vx:Math.cos(a)*s, vy:Math.sin(a)*s, l:1, c: Math.random() < .2 ? '#fff' : r.c, d: .01 + Math.random()*.01});
      }
    }
    function kare(t){
      ctx.globalCompositeOperation = 'destination-out'; ctx.fillStyle = 'rgba(0,0,0,.22)'; ctx.fillRect(0,0,W,H);
      ctx.globalCompositeOperation = 'lighter';
      if(t - start < SURE - 1200 && t > next){ at(); if(Math.random() < .4) at(); next = t + 350 + Math.random()*400; }
      rk = rk.filter(function(r){
        var dy = r.ty - r.y; r.x += (r.tx - r.x)*.06; r.y += dy*.06;
        ctx.fillStyle = r.c; ctx.beginPath(); ctx.arc(r.x, r.y, 2.4, 0, 7); ctx.fill();
        if(Math.abs(dy) < 6){ patlat(r); return false; } return true;
      });
      sp = sp.filter(function(p){
        p.vx *= .985; p.vy = p.vy*.985 + .045; p.x += p.vx; p.y += p.vy; p.l -= p.d;
        if(p.l <= 0) return false;
        ctx.globalAlpha = p.l; ctx.fillStyle = p.c; ctx.beginPath(); ctx.arc(p.x, p.y, 2, 0, 7); ctx.fill(); return true;
      });
      ctx.globalAlpha = 1;
      if(!closed) raf = requestAnimationFrame(kare);
    }
    raf = requestAnimationFrame(kare);
  }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', basla); else basla();
})();
