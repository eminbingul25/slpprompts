# Stil Rehberi

Bu kütüphanedeki her prompt aynı mantıkla yazılır. Yeni bir stil eklerken bu sayfaya uy.

## 1. Görsel dil (varsayılan)

Kütüphanenin "ev stili" şu kurallara dayanır. Değişkenlerle her biri değiştirilebilir.

| Unsur | Varsayılan |
|---|---|
| Zemin | Mat siyah (`#0A0A0A`) ya da tek nötr renk |
| Renk | Tek güçlü ana renk + nötrler (varsayılan: sinyal turuncu `#FF4D00`) |
| Kadraj | Ön görünüm ya da hafif açı, obje ortada, bol boşluk |
| Işık | Yumuşak stüdyo ışığı; malzemeye göre şerit ışık ya da arka ışık |
| Odak | Obje tek kahraman: kadrajda başka nesne yok |
| Kalite | Fotogerçekçi ya da gerçekçi 3D render, 2K, keskin |

## 2. Prompt formülü

Prompt'lar İngilizce yazılır (modeller en iyi İngilizce prompt'la çalışıyor), açıklamalar Türkçe. Sıra şöyle:

1. **Görev:** ne üretiliyor (`Photorealistic mockup of…`, `Turn the attached logo into…`, `Re-render the attached image as…`, `Relight the attached product photo…`)
2. **Koruma cümlesi:** eklenen tasarımın neyinin değişmeyeceği (aşağıya bak)
3. **Malzeme / teknik:** yüzey, doku, baskı yöntemi; somut ve fiziksel tarif
4. **Kusurlar:** gerçeklik veren küçük detaylar (kırışık, toz, kayık baskı, dikiş)
5. **Kadraj:** açı, konum, kadrajdaki boşluk
6. **Işık:** yön, sertlik, renk
7. **Zemin**
8. **Kalite:** stil etiketi + `2K`

## 3. Koruma cümleleri

Türe göre bunlardan birini kullan:

- **Mockup:** `Reproduce the artwork exactly - same layout, type, colors and proportions.`
- **Malzeme / 3D:** `Keep the logo's exact silhouette, proportions and letterforms.`
- **Baskı / efekt:** `Keep the composition and subject exactly.`
- **Işık:** `Keep the product, its shape, colors, labels and the camera angle exactly; change only the lighting and background.`

Model şekli bozuyorsa koruma cümlesini prompt'un en başına taşı.

## 4. Değişkenler

- Biçim: `{{BUYUK_HARF}}`, Türkçe karakter yok (`ZEMIN`, `ANA_RENK`, `KAGIT_RENGI`).
- Prompt'ta geçen her değişken, dosyadaki **Değişkenler** tablosunda varsayılanıyla birlikte yer alır.
- Renkleri hem adıyla hem HEX koduyla ver: `signal orange (#FF4D00)`.

## 5. Türler

| Tür | Girdi | Çıktı |
|---|---|---|
| `mockup` | Tasarım / logo | Tasarımın gerçek bir obje üzerinde fotoğrafı |
| `donusum` | Logo, görsel ya da ürün fotoğrafı | Aynı şeyin başka malzeme, teknik ya da ışıkla hali |

## 6. Model notları

- **Nano Banana Pro / 2 (Google Flow, Gemini):** Görseli ekle, prompt'u yapıştır. En tutarlı sonuçlar burada.
- **GPT Image (ChatGPT):** Koruma cümlesini başa koy. Yazılar daha iyi korunur, malzeme detayı biraz daha yumuşak çıkar.
- **Midjourney:** Bu kütüphane Midjourney için optimize edilmedi. Kullanacaksan görseli `--sref` / görsel referans olarak ver.

## 7. Durum alanı

Her dosyanın üst bilgisinde `durum` alanı var:

- `test-edilmedi`: yazıldı, henüz denenmedi
- `test-edildi`: en az bir modelde denendi, örnek çıktı `ornekler/` klasöründe
- `onayli`: ekipçe gözden geçirildi, müşteri işinde kullanılabilir

## 8. Kaynak ve özgünlük kuralı

- Prompt'lar **kendi cümlelerimizle** yazılır. Başka prompt kütüphanelerinin ya da satıcıların metinleri kopyalanmaz, birebir uyarlanmaz.
- Başkalarına ait görseller (referans galerileri, rakip örnekleri) bu repoya **konmaz**. `ornekler/` klasörüne yalnızca bizim ürettiğimiz görseller girer.
- Tarzı kaynağından değil, **teknikle** tarif et: "X'in görseli gibi" yerine "risograf, iki renk, kayık baskı" yaz.
