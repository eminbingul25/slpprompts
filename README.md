# Prompt Stil Kütüphanesi

Ajansın kendi AI görsel prompt kütüphanesi: mockup'lar, malzeme dönüşümleri, baskı efektleri, dokular ve ışık kurguları. Her stil; kopyalanıp kullanılacak bir prompt, değiştirilebilir değişkenler, kullanım adımları ve varyasyonlardan oluşur.

## Hızlı başlangıç

En kolayı: [`arayuz/index.html`](arayuz/index.html) dosyasını tarayıcıda aç. Stilleri numuneleriyle gezer, marka rengini bir kez girer, değişkenleri doldurup prompt'u tek tıkla kopyalarsın.

Elle kullanmak istersen:

1. Aşağıdaki katalogdan bir stil seç.
2. Dosyadaki **Prompt** bloğunu kopyala, `{{DEGISKEN}}`'leri doldur (marka rengi, zemin…).
3. Tasarımını / logonu / ürün fotoğrafını ekle.
4. Nano Banana Pro, Nano Banana 2 (Google Flow / Gemini) ya da GPT Image (ChatGPT) ile üret.
5. Beğendiğin çıktıyı `ornekler/<stil-id>/` klasörüne koy, dosyanın `durum` alanını güncelle.

Tasarımın oranı mockup'a uymuyorsa önce [yerleştirme yardımcısını](araclar/yerlestirme-yardimcisi.md) kullan.

## Klasörler

| Klasör | İçerik |
|---|---|
| `stiller/` | Stil dosyaları, kategoriye göre |
| `araclar/` | Yardımcı prompt'lar (yerleştirme vb.) |
| `sablonlar/` | Yeni stil şablonu |
| `ornekler/` | Bizim ürettiğimiz örnek çıktılar |
| `arayuz/` | Gezilebilir katalog arayüzü (`index.html` otomatik üretilir, düzenleme `sablon.html`'de) |
| `scripts/` | Katalog, denetim ve arayüz üretim script'i |
| `katalog.json` | Tüm stillerin makinece okunur listesi (otomatik) |

## Yeni stil eklemek

1. [`sablonlar/yeni-stil.md`](sablonlar/yeni-stil.md) dosyasını `stiller/<kategori>/<stil-adi>.md` olarak kopyala.
2. [Stil rehberine](STIL-REHBERI.md) göre doldur.
3. `python scripts/katalog.py` çalıştır: değişkenleri denetler, `katalog.json`'u ve aşağıdaki tabloyu günceller.

## Katalog

<!-- KATALOG:BASLA -->
Toplam **47** stil.

### Mockup (10)

| Stil | Etiketler | Oran | Durum |
|---|---|---|---|
| [Duvarda Afiş](stiller/mockup/afis-duvar.md) | afiş, poster, sokak, kampanya | 4:5 | test-edilmedi |
| [Kanvas Bez Çanta](stiller/mockup/bez-canta.md) | çanta, merch, tekstil | 4:5 | test-edilmedi |
| [Yol Kenarı Billboard](stiller/mockup/billboard.md) | açık hava, billboard, kampanya | 16:9 | test-edilmedi |
| [Hoodie Sırt Baskısı](stiller/mockup/hoodie-sirt.md) | hoodie, giyim, merch | 4:5 | test-edilmedi |
| [Alüminyum İçecek Kutusu](stiller/mockup/icecek-kutusu.md) | ambalaj, içecek, kutu | 4:5 | test-edilmedi |
| [Karton Kahve Bardağı](stiller/mockup/kahve-bardagi.md) | ambalaj, kafe, bardak | 4:5 | test-edilmedi |
| [Oluklu Kargo Kutusu](stiller/mockup/kargo-kutusu.md) | ambalaj, e-ticaret, karton | 1:1 | test-edilmedi |
| [Kartvizit Yığını](stiller/mockup/kartvizit-yigini.md) | kartvizit, kurumsal kimlik, kırtasiye | 4:3 | test-edilmedi |
| [Ciltli Kitap](stiller/mockup/kitap-kapagi.md) | yayın, kitap, kapak | 4:5 | test-edilmedi |
| [Kesimli Sticker](stiller/mockup/sticker.md) | sticker, merch, dijital baskı | 1:1 | test-edilmedi |

### Malzeme & 3D (14)

| Stil | Etiketler | Oran | Durum |
|---|---|---|---|
| [Buzlu Cam](stiller/malzeme-3d/buzlu-cam.md) | cam, premium, 3D logo | 1:1 | test-edilmedi |
| [Dikenli Telli Krom](stiller/malzeme-3d/dikenli-tel-krom.md) | krom, dikenli tel, agresif, 3D logo | 1:1 | test-edilmedi |
| [Elmas Mücevher](stiller/malzeme-3d/elmas-mucevher.md) | mücevher, elmas, lüks, 3D logo | 1:1 | test-edilmedi |
| [Gökkuşağı Metal](stiller/malzeme-3d/gokkusagi-metal.md) | metal, iridesan, y2k, 3D logo | 1:1 | test-edilmedi |
| [Jelibon](stiller/malzeme-3d/jelibon.md) | gıda, şeker, eğlenceli | 1:1 | test-edilmedi |
| [Gümüş Tılsım](stiller/malzeme-3d/kazinmis-tilsim.md) | gümüş, takı, kabartma, 3D logo | 1:1 | test-edilmedi |
| [Sıvı Krom](stiller/malzeme-3d/krom-sivi-metal.md) | krom, metal, 3D logo, y2k | 1:1 | test-edilmedi |
| [Mermer Oyma](stiller/malzeme-3d/mermer-oyma.md) | taş, mermer, lüks, heykel | 1:1 | test-edilmedi |
| [Örgü Yün](stiller/malzeme-3d/orgu-yun.md) | örgü, tekstil, el yapımı | 1:1 | test-edilmedi |
| [Peluş Kürk](stiller/malzeme-3d/pelus-kurk.md) | peluş, tekstil, sıcak | 1:1 | test-edilmedi |
| [Şeffaf Plastik](stiller/malzeme-3d/seffaf-plastik.md) | plastik, şeffaf, y2k, 3D logo | 1:1 | test-edilmedi |
| [Sırlı Seramik](stiller/malzeme-3d/seramik-sir.md) | seramik, el yapımı, obje | 1:1 | test-edilmedi |
| [Simli Emaye Rozet](stiller/malzeme-3d/simli-emaye-rozet.md) | rozet, pin, emaye, merch | 1:1 | test-edilmedi |
| [Şişme Plastik](stiller/malzeme-3d/sisme-plastik.md) | şişme, plastik, oyuncak, 3D logo | 1:1 | test-edilmedi |

### Baskı & Efekt (8)

| Stil | Etiketler | Oran | Durum |
|---|---|---|---|
| [Teknik Çizim (Blueprint)](stiller/baski-efekt/blueprint.md) | blueprint, teknik çizim, çizgi | kaynak | test-edilmedi |
| [CRT Fosfor Ekran](stiller/baski-efekt/crt-fosfor.md) | crt, ekran, retro, teknoloji | kaynak | test-edilmedi |
| [Fotokopi](stiller/baski-efekt/fotokopi.md) | fotokopi, zine, punk, grunge | kaynak | test-edilmedi |
| [Veri Bozulması (Glitch)](stiller/baski-efekt/glitch.md) | glitch, dijital, bozulma | kaynak | test-edilmedi |
| [Halftone Nokta](stiller/baski-efekt/halftone-nokta.md) | halftone, baskı, retro | kaynak | test-edilmedi |
| [Risograf](stiller/baski-efekt/risograf.md) | risograf, baskı, zine | kaynak | test-edilmedi |
| [Serigrafi Stencil](stiller/baski-efekt/serigrafi-stencil.md) | serigrafi, posterize, baskı | kaynak | test-edilmedi |
| [1-Bit Dither](stiller/baski-efekt/tek-bit-dither.md) | piksel, dither, dijital, retro | kaynak | test-edilmedi |

### Doku & Yüzey (6)

| Stil | Etiketler | Oran | Durum |
|---|---|---|---|
| [Sokak Afişi Yapıştırma](stiller/doku-yuzey/afis-yapistirma.md) | kağıt, sokak, afiş, doku | 4:5 | test-edilmedi |
| [Buruşturulup Açılmış Kağıt](stiller/doku-yuzey/burusuk-kagit.md) | kağıt, buruşuk, doku | 4:5 | test-edilmedi |
| [Holografik Folyo](stiller/doku-yuzey/holografik-folyo.md) | holografik, folyo, y2k, doku | 4:5 | test-edilmedi |
| [Oluklu Karton Baskı](stiller/doku-yuzey/karton-baski.md) | karton, ambalaj, doku | 4:5 | test-edilmedi |
| [Şeffaf Plastik Kılıf](stiller/doku-yuzey/plastik-kilif.md) | plastik, kılıf, parlak | 4:5 | test-edilmedi |
| [Yırtık Kenar](stiller/doku-yuzey/yirtik-kenar.md) | kağıt, yırtık, kolaj | 4:5 | test-edilmedi |

### Işık (5)

| Stil | Etiketler | Oran | Durum |
|---|---|---|---|
| [Arka Işık Halesi](stiller/isik-render/arka-isik-hale.md) | ışık, dramatik, ürün | kaynak | test-edilmedi |
| [Neon Yansıma](stiller/isik-render/neon-yansima.md) | ışık, neon, gece, siberpunk | kaynak | test-edilmedi |
| [Pencere Gölgesi](stiller/isik-render/pencere-golgesi.md) | ışık, gün ışığı, lifestyle | kaynak | test-edilmedi |
| [Sert Flaş](stiller/isik-render/sert-flas.md) | ışık, flaş, editoryal, moda | kaynak | test-edilmedi |
| [Stüdyo Softbox](stiller/isik-render/softbox-urun.md) | ışık, stüdyo, e-ticaret | kaynak | test-edilmedi |

### Dijital Grafik (4)

| Stil | Etiketler | Oran | Durum |
|---|---|---|---|
| [Cam Piksel İkon](stiller/dijital-grafik/cam-piksel-ikon.md) | ikon, piksel, cam, arayüz | 1:1 | test-edilmedi |
| [Yumuşak Gradyan](stiller/dijital-grafik/gradyan.md) | gradyan, soyut, afiş, arka plan | kaynak | test-edilmedi |
| [Low-Poly 3D](stiller/dijital-grafik/low-poly.md) | low-poly, 3D, retro oyun | 1:1 | test-edilmedi |
| [Eski Paint Çizimi](stiller/dijital-grafik/paint-cizim.md) | piksel, naif, retro, eğlenceli | kaynak | test-edilmedi |
<!-- KATALOG:BITIR -->

## Kullanım notu

Prompt'lar ajansın kendi çalışmasıdır, müşteri işlerinde serbestçe kullanılabilir. Üretilen görsellerin hakları kullanılan AI servisinin şartlarına bağlıdır; müşteriye teslim öncesi ilgili servisin ticari kullanım koşullarını kontrol edin. Ayrıntı: [Stil rehberi §8](STIL-REHBERI.md#8-kaynak-ve-özgünlük-kuralı).
