# Geliştirme notları

Bu klasör sitenin **kaynağıdır**. Alt çizgiyle başladığı için GitHub Pages (Jekyll) tarafından yayımlanmaz.

## 1. Site nasıl üretiliyor?

```
_gelistirme/index_base.html   ─┐
_gelistirme/build_pages.py     ├─▶ index.html + vakif, faaliyet, genclik, akademi, gelecek, projeler, yonetim (.html) + sitemap.xml
_gelistirme/gelecek_index.py   │   (Apikültür Gelecek'in ana sayfa/menü/footer eklemeleri)
_gelistirme/sadelestirme.py    │   (ana sayfanın özet hâli; vizyon, misyon ve beş eksenin kısa metinleri)
_gelistirme/gorsel.py          │   (giriş slaytı, paralaks arka planlar, fotoğraf bantları, Kovan Sahiplenme kartı)
_gelistirme/gelecek_page.py   ─┘   (gelecek.html sayfası)

_gelistirme/build_en.py  + en_text.py  ─▶  en/ altındaki İngilizce sayfalar
```

Çalıştırma (repo kökünden, Python 3, ek paket gerekmez):

```bash
python3 _gelistirme/build_pages.py
python3 _gelistirme/build_en.py
```

Kontrol: `build_en.py` çıktısında **`kullanılmayan sözlük anahtarı: 0`** ve **`SORUNLAR: 0`** görülmeli. Betikler canlı dosyaları birebir yeniden üretir (`git diff` boş olmalı).

> **Önemli:** Üretilen `.html` dosyalarını elle düzenlemeyin; bir sonraki üretimde ezilir. Değişikliği betiklerde yapın.
> İstisnalar (elle düzenlenir): `senet.html`, `assets/programlar.json`, görseller.

### Türkçe bir metin değişince

1. Metni `build_pages.py` / `gelecek_*.py` içinde (ana sayfa için çoğu zaman `index_base.html` + `build_pages.py`'deki `once(...)` değişiklikleri) değiştirin.
2. `en_text.py` içindeki sözlükte eski Türkçe anahtarı yenisiyle değiştirip İngilizcesini yazın.
3. `build_en.py`, Türkçe karakter içeren çevrilmemiş metinleri listeler; Türkçe karakter içermeyen kısa kelimeler (ör. "Proje") gözden kaçabilir, onları elle kontrol edin.

### İngilizce sayfa adları

| TR | EN |
|---|---|
| index.html | en/ |
| vakif.html | en/about.html |
| faaliyet.html | en/areas-of-work.html |
| genclik.html | en/youth.html |
| akademi.html | en/academy.html |
| gelecek.html | en/future.html |
| projeler.html | en/projects.html |
| yonetim.html | en/governance.html |

Senet yalnızca Türkçedir (`senet.html`) ve yalnızca Yönetim & Şeffaflık sayfasından bağlanır.

## 2. Canlı yayın (apikulturvakfi.org)

- Canlı adres: **https://apikulturvakfi.org/** (cPanel hesabı: `apikulturvakfi`, sunucu `lin4.domainhizmetleri.com`, klasör `public_html/`). GitHub Pages adresi önizleme olarak çalışmaya devam eder; sayfalardaki canonical adresler .org'u gösterir.
- `main` dalına her gönderimde `.github/workflows/yayin.yml` siteyi FTPS ile sunucuya yükler (`_gelistirme`, `.github`, `README.md` ve zip dosyaları hariç). Şifre repoda değil, GitHub → Settings → Secrets and variables → Actions → `FTP_PASSWORD` içindedir. Şifre değişirse yalnızca bu secret güncellenir. Elle tetiklemek için: Actions → "Canlıya yayın" → Run workflow.
- **Önizleme:** `claude/...` dallarına her gönderimde `.github/workflows/onizleme.yml` siteyi **https://apikulturvakfi.org/onizleme/** adresine yükler (arama motorlarına kapalı: noindex + robots.txt). Canlı site yalnızca `main`'den yüklenir; önizleme onaylanınca değişiklikler `main`'e alınır.
- `.htaccess`: ana sayfa olarak `index.html` açılır. SSL aktif; http → https yönlendirmesi cPanel'de açık (dosyadaki yönlendirme satırları bu yüzden yorumda).
- Adresler `build_pages.py` → `BASE_URL`, `build_en.py` → `BASE`, `index_base.html`, `robots.txt`, `senet.html` içinde.

## 3. Apikültür Gelecek: açık program ekleme

Betik çalıştırmaya gerek yoktur. `assets/programlar.json` dosyası (GitHub web arayüzünden de) düzenlenir; kartlar `gelecek.html` ve `en/future.html` sayfalarında kendiliğinden görünür, liste boşken "Yeni programlarımız hazırlanıyor" kutusu çıkar.

```json
[
  {
    "durum": "acik",
    "tr": {"ad": "2027 Gelecek Bursları", "ozet": "Kısa açıklama", "kimler": "…", "destek": "…", "son_basvuru": "…", "link": "https://…"},
    "en": {"ad": "2027 Future Scholarships", "ozet": "Short description", "kimler": "…", "destek": "…", "son_basvuru": "…", "link": "https://…"}
  }
]
```

`durum`: `acik` (Başvuruya açık), `yakinda` (Yakında), `kapandi` (Başvurular kapandı), `sonuclandi` (Sonuçlandı).

Ön kayıt formu şu an bilgileri kullanıcının e-posta uygulamasında `info@apikulturvakfi.org` adresine hazır e-posta olarak açar (sunucu yok). İleride bir form servisi (Formspree, Tally vb.) bağlanabilir: `gelecek_page.py` içindeki `G_SCRIPT` bölümündeki gönderim kısmı değiştirilir.

## 4. Önizleme ve paylaşım görselleri (isteğe bağlı)

- `onizleme/build_preview2.py`: Tailwind CDN'e erişmeden birebir önizleme üretir. `onizleme/calisma/tw` altında `npm i tailwindcss@3.4.17 @tailwindcss/forms @tailwindcss/container-queries playwright-core material-symbols`, `onizleme/calisma/fonts` altında fontsource paketleri (outfit, hanken-grotesk, ibm-plex-mono) gerekir.
- `onizleme/og.html`, `og_en.html`: paylaşım görsellerinin kaynağı. `node onizleme/og.js <og.html yolu> assets/og-image.png` (EN için `assets/og-image-en.png`). Görsel değişince sayfalardaki `?v=` sürümünü artırın (`build_pages.py` → `og-surum`, şu an `?v=4`; `build_en.py` → `og-image-en.png?v=2`).
- Favicon, apple-touch-icon, senet sayfası başlığı ve paylaşım görsellerindeki işaret, resmî logodan (`assets/logo.png`) kırpılan `assets/logo-mark.png`'dir. Eski çizim (yeniden çizilmiş SVG arı) artık hiçbir yerde kullanılmıyor.

## 5. Tasarım ve editoryal kurallar

- Tasarım dili: Tailwind + `tailwind.config` token'ları; Outfit (başlık), Hanken Grotesk (gövde). Renkler: terracotta `#B82618`, amber `#EA8512`, espresso `#33261B`, ekru `#F9EFE3`, zemin `#fff8f5`.
- "Yapay zekâ kokmasın": chip/pill bulutu yok; mono büyük harf "eyebrow" etiketleri ve `Bilim · Eğitim · …` gibi noktalı slogan satırları yok; cümle ortasında " — " yok; büyük amber başlık yok; az sayıda, tutarlı kart tipi.
- Rakamlar: proje rakamları yalnızca ilgili projede ve dönemiyle (Arı Dostum: 30 okul, 14.895 öğrenci, 2024–2025, Kartal). Uydurma/boş "etki" sayacı yok.
- Vakıf / faaliyet / proje / iş birliği–temsil ayrımı korunur. ICYB header, hero ve footer'da yer almaz.
- "kamu yararı" / "public benefit" ifadesi kullanılmaz (hukuki statü çağrışımı). Senet Md.7: organlar Mütevelli Heyeti ve Yönetim Kurulu; Bilim ve Danışma Kurulu destek yapılarıdır.
- Yazım: "Apikültür" (sitenin her yerinde), "iş birliği" ayrı (TDK).

## 6. Alınan kararlar (özet)

- Menü: Vakıf · Faaliyet Alanlarımız · Gençlik · Akademi & Bilim · Apikültür Gelecek · Projeler · Yönetim & Şeffaflık · İletişim · Bağış Yap (açılır alt menü yok). Aralık 2026'dan itibaren menü her ekranda hamburger: header'da yalnızca logo, EN/TR, Bağış Yap ve menü düğmesi; masaüstünde menü sağa yaslı panel olarak açılır (`gorsel.py` → 5).
- **Vakıf senedi tek yerde:** Yönetim & Şeffaflık → Şeffaflık Merkezi satırı (Oku / PDF). Senedi yayımlama zorunluluğu olmadığı için menüde, header'da, footer'da, ana sayfada ve diğer sayfalarda senet bağlantısı ya da "senede göre / Md." atfı yok.
- **Ana sayfa özettir (Kasım 2026):** her bölüm tek kısa paragraf + ilgili sayfaya bağlantı. ICYB/IMYB ayrıntısı, kulüp modeli, kurul kartları, Gelecek programlarının açıklamaları, proje açıklamaları yalnızca iç sayfalarda. Aynı cümle iki yerde geçmesin; yeni metin eklerken önce iç sayfada olup olmadığına bakın.
- **Vizyon, misyon ve beş eksen** kurul onaylı metinlerdir (Kasım 2026). Vizyon: kurul başkanının ilk metni, yalnızca yazım ve anlatım düzeltmeleriyle ("A sürümü", 3 Kasım 2026). Misyon: "amacı ile" çıkarılmış ve dil düzeltmeli hâli; kurulun son onayı bekleniyor. Kaynak: `sadelestirme.py` (`VIZYON`, `MISYON`, `EKSENLER_KISA`) ve `build_pages.py` (`AXES`). Çatı ilke: ekosistemin sürdürülebilirliği. Eksenler ve sayfa çapaları: 01 `koloni-sagligi`, 02 `biyocesitlilik-verimlilik`, 03 `genclik-modern-aricilik`, 04 `etik-aricilik`, 05 `is-birligi`.
- Header'da EN/TR dil butonu; varsayılan Türkçe, otomatik yönlendirme yok.
- Apikültür Gelecek: 5 program (Gelecek Bursları, Genç Bilim, Araştır, Dünyaya Açıl, Sahada Gelecek). AKG dokümanları hazır; değerlendirme ve SSS taahhütleri bunlara dayanır. Ayrı "Etki" bölümü yok.
- **Paralaks:** `.plx` sınıflı görsel, kapsayıcısına göre kaydırmayla hafifçe hareket eder (`gorsel.py` → `GORSEL_JS`). "Hareketi azalt" ayarı açıksa hareket ve otomatik slayt geçişi yok. Yeni bölüm arka planı eklerken görsele `class="plx"` vermek yeterli.
- **Giriş slaytı:** 2 slayt (vakıf girişi + Kovan Sahiplenme Programı), 8 sn'de bir geçer, fare üzerindeyken durur. Slayt eklemek için `gorsel.py` → `SLAYT2` örneği ve `DOTS`.
- **Kovan Sahiplenme Programı (APIHOUSE):** Projeler sayfasında ilk sırada; vakıf ve APIHOUSE'u ayrı başlıklarla değil, tek bir "birlikte" anlatısıyla sunar. En altta apihouse.co ve Gençlik Kulüpleri bağlantısı. Bağış tutarı, belge metni ve imza konusu vakıf ile APIHOUSE arasında netleşince eklenecek; o zamana kadar sitede tutar yazmıyor.
- Beş eksenin 01–05 numaraları korunur; diğer süs numaraları kaldırıldı. Arıcı eğitimi eksen değil, 03 altında bir çalışma başlığıdır ("ilgili kurum ve birliklerle iş birliği içinde katkı").
- Arı Dostum Olur Musun? durumu: Devam ediyor. COLOSS uluslararası ağlar listesinde.

## 7. Vakıftan beklenenler

- KVKK aydınlatma metni, Gizlilik ve Çerez politikaları (footer bağlantıları boş; metin gelince ön kayıt formu yeniden açılacak).
- Adres: Şişli mi, senetteki Beylikdüzü mü?
- FAO, Apimondia, COLOSS ile ilişkinin türü; ICYB ifadesi (özellikle İngilizce).
- Takvim (19 Mayıs 2026, 23 Nisan 2027, Temmuz 2027 / DAGEM) ve kulüp modeli bilgilerinin teyidi.
- Diğer dört projenin durum etiketleri (Planlama / Geliştirme / Araştırma).
- Kuruluş paragrafı (Muzaffer Yıldırım, Yıldırım Plastik, Apimaye).
- Bizim yaptığımız İngilizce çevirilerin ve program adlarının (Apiculture Future, Future Scholarships, Young Science, Research Grants, Go Global, Future in the Field, Future Network, Future Fund) onayı.
- SSS / değerlendirme metinlerinin AKG ile birebir uyumu ("Komisyon", maddi hata inceleme, fikrî haklar).
- ICYB logosu; genç ve insan odaklı fotoğraflar.

## 8. Sonraki işler

- **Apikültür Akademi** ayrı başlık/sayfa olacak (şu an Akademi & Bilim sayfasında bir bölüm).
- Ön kayıt formu KVKK aydınlatma metni gelene kadar kapalı: `gelecek_page.py` → `ONKAYIT_FORMU = True` yapılınca geri gelir (onay kutusunu KVKK metnine bağlayın). Formun İngilizce metinleri `en_text.py` → `T_FORM` içinde duruyor.
- Ön kayıt formuna gerçek bir form servisi bağlanması (KVKK metniyle birlikte).
- Program sayısı artınca alt program sayfaları.
