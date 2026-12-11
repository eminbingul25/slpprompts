---
id: mk-hoodie-sirt
baslik: Hoodie Sırt Baskısı
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [hoodie, giyim, merch]
durum: test-edilmedi
---

# Hoodie Sırt Baskısı

> Görünmez mankende hoodie, sırtta büyük baskı.

## Prompt

```text
Photorealistic mockup: a {{ANA_RENK}} oversized heavyweight hoodie photographed from behind on an invisible mannequin, hood down, against a {{ZEMIN}} background. The attached artwork is printed large across the upper back, reproduced exactly, following the soft folds of the fabric without distorting the design. Brushed fleece cotton texture, ribbed cuffs and hem visible. Centered, the whole garment in frame, straight-on view. Soft key light from above, subtle rim light separating the garment from the background. Clean fashion e-commerce look, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Ön göğüs logosu için `small chest print on the front, left side` ve `photographed from the front` yaz.

## Varyasyonlar

Prompt'un sonuna ekle:

- Puff baskı: `raised puff-print ink`
- Nakış: `embroidered with visible thread texture`

## Örnek çıktılar

`ornekler/mk-hoodie-sirt/` klasörüne kendi ürettiğimiz görselleri koy.
