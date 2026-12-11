---
id: mk-icecek-kutusu
baslik: Alüminyum İçecek Kutusu
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [ambalaj, içecek, kutu]
durum: test-edilmedi
---

# Alüminyum İçecek Kutusu

> 330 ml ince kutu, şerit ışıkla parlak reklam görünümü.

## Prompt

```text
Photorealistic mockup of a 330 ml slim aluminum can with a {{ANA_RENK}} base coat, standing upright on a {{ZEMIN}} surface. The attached label artwork wraps around the can body, reproduced exactly and curving with the cylinder; the central part of the design faces the camera. Brushed aluminum top and bottom rims, {{BUGU}}. Straight-on eye-level view, can centered. Two softbox strip lights create vertical highlights on both sides. Glossy beverage advertising look, crisp detail, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |
| `{{BUGU}}` | fine condensation droplets | Yüzeydeki su damlaları (istemiyorsan `dry surface`) |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Etiket tasarımını yatay açılım (yaklaşık 2.5:1) olarak hazırla.

## Varyasyonlar

Prompt'un sonuna ekle:

- Buzda: `half buried in crushed ice`
- Seri: `three cans in different colorways`

## Örnek çıktılar

`ornekler/mk-icecek-kutusu/` klasörüne kendi ürettiğimiz görselleri koy.
