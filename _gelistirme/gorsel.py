# build_pages.py içinden exec edilir (idx, once, ARROW, re, sys hazır). sadelestirme.py'den sonra çalışır.
# ---- Görsel güçlendirme (Aralık 2026): giriş slaytı (APIHOUSE), paralaks arka planlar ve fotoğraf bantları ----
# Paralaks: .plx sınıflı görsel, kapsayıcısına göre kaydırmayla hafifçe hareket eder.
# "Hareketi azalt" ayarı açık olan kullanıcılarda hareket ve otomatik slayt geçişi yoktur.

GORSEL_CSS = '''        .plx { position:absolute; left:0; top:-12%; width:100%; height:124%; object-fit:cover; will-change:transform; }
        .hero-stack { display:grid; }
        .hero-slide { grid-area:1/1; position:relative; display:flex; align-items:center; opacity:0; visibility:hidden; transition:opacity 1s ease, visibility 0s linear 1s; }
        .hero-slide.is-active { opacity:1; visibility:visible; transition:opacity 1s ease; }
        .hero-dots button { width:10px; height:10px; border-radius:9999px; background:rgba(255,255,255,.45); transition:all .3s ease; }
        .hero-dots button[aria-current="true"] { width:30px; background:#EA8512; }
        @media (prefers-reduced-motion: reduce){ .hero-slide{ transition:none } }
'''
idx = once(idx, '    </style>', GORSEL_CSS + '    </style>', "gorsel-css")

GORSEL_JS = r'''<script>
(function(){
  var rm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hs = document.querySelector('[data-hero]');
  if (hs) {
    var slides = [].slice.call(hs.querySelectorAll('.hero-slide')), dots = [].slice.call(hs.querySelectorAll('.hero-dots button')), cur = 0, timer = null;
    var show = function(i){
      cur = (i + slides.length) % slides.length;
      slides.forEach(function(s, k){ var on = k === cur; s.classList.toggle('is-active', on); s.setAttribute('aria-hidden', on ? 'false' : 'true'); s.inert = !on; });
      dots.forEach(function(d, k){ d.setAttribute('aria-current', k === cur ? 'true' : 'false'); });
    };
    var stop = function(){ if (timer) { clearInterval(timer); timer = null; } };
    var play = function(){ if (rm || slides.length < 2) return; stop(); timer = setInterval(function(){ show(cur + 1); }, 8000); };
    dots.forEach(function(d, k){ d.addEventListener('click', function(){ show(k); play(); }); });
    hs.addEventListener('mouseenter', stop); hs.addEventListener('mouseleave', play);
    hs.addEventListener('focusin', stop); hs.addEventListener('focusout', play);
    var x0 = null;
    hs.addEventListener('touchstart', function(e){ x0 = e.touches[0].clientX; }, {passive:true});
    hs.addEventListener('touchend', function(e){ if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) { show(cur + (dx < 0 ? 1 : -1)); play(); } x0 = null; }, {passive:true});
    document.addEventListener('visibilitychange', function(){ if (document.hidden) stop(); else play(); });
    show(0); play();
  }
  if (rm) return;
  var els = [].slice.call(document.querySelectorAll('.plx'));
  if (!els.length) return;
  var ticking = false;
  var upd = function(){
    var vh = window.innerHeight;
    els.forEach(function(el){
      var r = el.parentElement.getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) return;
      var p = (r.top + r.height / 2 - vh / 2) / (vh + r.height);
      el.style.transform = 'translate3d(0,' + (-p * 18).toFixed(2) + '%,0)';
    });
    ticking = false;
  };
  window.addEventListener('scroll', function(){ if (!ticking) { ticking = true; requestAnimationFrame(upd); } }, {passive:true});
  window.addEventListener('resize', upd);
  upd();
})();
</script>
'''
idx = once(idx, '</body></html>', GORSEL_JS + '</body></html>', "gorsel-js")

# ---- 1) Giriş: iki slayt (vakıf + APIHOUSE Kovan Sahiplenme Projesi) ----
HERO_OPEN = '<section class="relative min-h-[90vh] flex items-center pt-32 pb-16 overflow-hidden" id="top">\n'
i = idx.index(HERO_OPEN); j = idx.index('</section>\n', i)
hero_in = idx[i + len(HERO_OPEN):j]
cue_i = hero_in.index('<a href="#hakkimizda" class="scroll-cue')
cue = hero_in[cue_i:]
bg_end = hero_in.index('</div></div>\n') + len('</div></div>\n')
bg1 = hero_in[:bg_end]
content1 = hero_in[bg_end:cue_i]
content1 = once(content1, '<div class="max-w-[1180px] mx-auto px-7 relative z-10 w-full">', '<div class="max-w-[1180px] mx-auto px-7 relative z-10 w-full pt-32 pb-24">', "hero-icerik")
SLAYT2 = f'''<div class="hero-slide" aria-hidden="true" inert>
<div class="absolute inset-0 z-0"><img alt="Petekli çerçeveyi tutan arıcı" class="w-full h-full object-cover" src="assets/img/arici-cerceve-tarla.jpg" loading="lazy"/><div class="absolute inset-0 bg-gradient-to-r from-espresso/95 via-espresso/80 to-espresso/50 md:via-espresso/70 md:to-espresso/10"></div></div>
<a href="projeler.html#kovan-sahiplenme" class="absolute inset-0 z-[5]" tabindex="-1" aria-hidden="true"></a>
<div class="max-w-[1180px] mx-auto px-7 relative z-10 w-full pt-32 pb-24 pointer-events-none">
<div class="max-w-3xl">
<p class="text-amber font-semibold text-lg mb-5">APIHOUSE iş birliğiyle</p>
<h2 class="font-display-hero text-display-hero-mobile md:text-display-hero text-white mb-8 leading-[1.05]">Bir kovan sahiplenin, <span class="text-amber">arılara destek olun.</span></h2>
<p class="font-body-lede text-white/85 mb-10 max-w-2xl">Kovan Sahiplenme Projesi’nde her sahiplenme, Apikültür Vakfı iş birliğiyle bir okuldaki arıcılık kulübüne kovan ve arıcı desteği sağlar.</p>
<a class="pointer-events-auto inline-flex items-center gap-2 bg-amber text-espresso px-9 py-4 rounded-full font-bold text-lg hover:shadow-xl hover:-translate-y-1 transition-all group" href="projeler.html#kovan-sahiplenme">Projeyi İncele {ARROW}</a>
</div>
</div>
</div>
'''
DOTS = ('<div class="absolute inset-x-0 bottom-8 z-20"><div class="max-w-[1180px] mx-auto px-7 flex items-center gap-2.5 hero-dots">'
        '<button type="button" aria-label="1. slayt: Apikültür Vakfı"></button><button type="button" aria-label="2. slayt: APIHOUSE Kovan Sahiplenme Projesi"></button></div></div>\n')
idx = idx[:i] + ('<section class="relative min-h-[90vh] overflow-hidden hero-stack" id="top" data-hero aria-roledescription="carousel" aria-label="Öne çıkanlar">\n'
                 '<div class="hero-slide is-active">\n' + bg1 + content1 + '</div>\n' + SLAYT2 + DOTS + cue) + idx[j:]

# ---- 2) Paralaks arka planlar: Apikültür Gelecek ve Destek Olun ----
idx = once(idx, '<img src="assets/img/youth-frame.jpg" alt="" class="w-full h-full object-cover" loading="lazy" style="filter:blur(6px);transform:scale(1.1)"/><div class="absolute inset-0" style="background:linear-gradient(160deg, rgba(51,38,27,0.94), rgba(40,29,20,0.91) 55%, rgba(28,20,13,0.95))"></div>',
           '<img src="assets/img/arici-cerceve-eldiven.jpg" alt="" class="plx" loading="lazy" style="filter:blur(2px)"/><div class="absolute inset-0" style="background:linear-gradient(160deg, rgba(51,38,27,0.90), rgba(40,29,20,0.82) 55%, rgba(28,20,13,0.92))"></div>', "gelecek-bg")
idx = once(idx, '<img src="assets/images.jpg" alt="" class="w-full h-full object-cover" style="filter:blur(7px);transform:scale(1.12)"/>',
           '<img src="assets/img/gunbatimi-arilar.jpg" alt="" class="plx" loading="lazy" style="filter:blur(3px)"/>', "destek-bg")

# ---- 3) Metinsiz fotoğraf bantları ----
def bant(img):
    return (f'<!-- Fotoğraf bandı -->\n<div class="relative h-[38vh] min-h-[260px] max-h-[460px] overflow-hidden" aria-hidden="true">'
            f'<img src="assets/img/{img}" alt="" loading="lazy" class="plx"/></div>\n')
idx = once(idx, '<!-- Gençlik & Uluslararası Temsil -->\n', bant("arici-cerceve-gokyuzu.jpg") + '<!-- Gençlik & Uluslararası Temsil -->\n', "bant-1")
idx = once(idx, '<!-- Ulusal & Uluslararası İş Birlikleri -->\n', bant("pembe-cicek-ari.jpg") + '<!-- Ulusal & Uluslararası İş Birlikleri -->\n', "bant-2")

# ---- 4) Ana sayfa proje kartları: APIHOUSE Kovan Sahiplenme Projesi ilk sırada (3 + 3 düzen) ----
KART_ILK = '<a href="projeler.html#ari-dostum" class="group block reveal-on-scroll'
idx = once(idx, KART_ILK,
           '<a href="projeler.html#kovan-sahiplenme" class="group block reveal-on-scroll shrink-0 basis-[80%] sm:basis-[46%] md:basis-auto snap-start lg:col-span-2">'
           '<div class="overflow-hidden rounded-2xl mb-6 h-72 relative"><img alt="Petekli çerçeveyi tutan arıcı" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700" src="assets/img/arici-cerceve-tarla.jpg"/>'
           '<span class="absolute top-4 right-4 text-[11px] font-bold px-3 py-1 rounded-full bg-white/90 text-espresso">Yeni</span></div>'
           '<h3 class="font-headline-md text-xl mb-3 text-espresso">APIHOUSE Kovan Sahiplenme Projesi</h3>'
           '<span class="mt-4 inline-flex items-center gap-1.5 text-terracotta text-sm font-bold">Projeyi İncele <span class="material-symbols-outlined text-[18px] group-hover:translate-x-1 transition-transform">arrow_forward</span></span></a>\n'
           + KART_ILK, "kart-kovan")
idx = once(idx, 'snap-start lg:col-span-2 lg:col-start-2">', 'snap-start lg:col-span-2">', "kart-duzen")

# ---- 5) Header: menü her ekran boyutunda hamburger (Aralık 2026) ----
# Header'da yalnızca logo, EN/TR, Bağış Yap ve menü düğmesi kalır. Masaüstünde menü sağa yaslı bir panel olarak açılır.
idx, n = re.subn(r'<nav class="hidden xl:flex items-center gap-4">.*?</nav>\n', '', idx, count=1, flags=re.S)
if n != 1: print("!! masaüstü menü", n); sys.exit(1)
idx = once(idx, 'aria-expanded="false" class="xl:hidden inline-flex items-center justify-center w-10 h-10',
           'aria-expanded="false" aria-controls="mobile-menu" class="inline-flex items-center justify-center w-10 h-10', "menu-btn")
idx = once(idx, '<div id="mobile-menu" class="xl:hidden fixed inset-x-0 top-24 z-[99] bg-white backdrop-blur-md border-b border-outline-variant/20 shadow-xl origin-top ',
           '<div id="mobile-menu" class="fixed inset-x-0 top-24 z-[99] lg:inset-x-auto lg:right-[max(1.75rem,calc(50vw_-_562px))] lg:top-[5.75rem] lg:w-[380px] lg:rounded-3xl lg:border lg:origin-top-right bg-white backdrop-blur-md border-b border-outline-variant/20 shadow-xl origin-top ', "menu-panel")
idx = once(idx, '<a class="mt-4 inline-flex items-center justify-center bg-terracotta text-white px-6 py-3.5 rounded-full font-bold" href="#destek">Bağış Yap</a>',
           '<a class="mt-4 lg:hidden inline-flex items-center justify-center bg-terracotta text-white px-6 py-3.5 rounded-full font-bold" href="#destek">Bağış Yap</a>', "menu-bagis")
MENU_JS = r"""<script>
(function(){
  var b = document.getElementById('menu-btn'), m = document.getElementById('mobile-menu');
  if (!b || !m) return;
  var acik = function(){ return b.getAttribute('aria-expanded') === 'true'; };
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && acik()) { b.click(); b.focus(); } });
  document.addEventListener('click', function(e){ if (acik() && !m.contains(e.target) && !b.contains(e.target)) b.click(); });
})();
</script>
"""
idx = once(idx, '</body></html>', MENU_JS + '</body></html>', "menu-js")
