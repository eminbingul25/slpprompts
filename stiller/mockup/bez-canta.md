---
id: mk-bez-canta
baslik: Kanvas Bez Çanta
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [çanta, merch, tekstil]
durum: test-edilmedi
---

# Kanvas Bez Çanta

> Askıda duran kanvas çantanın önüne serigrafi baskı.

## Prompt

```text
Photorealistic mockup of a {{ANA_RENK}} heavy canvas tote bag hanging flat from a hook against a {{ZEMIN}} background. The attached artwork is screen printed on the front panel, centered, reproduced exactly - same shapes, type and proportions - scaled to about {{BASKI_BOYU}} of the panel width. Ink sits in the weave with slight texture, natural fabric folds near the handles. Straight-on view, bag centered, the whole bag in frame with even padding. Soft frontal studio light with a gentle top gradient. Clean, minimal editorial product shot, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |
| `{{BASKI_BOYU}}` | 60% | Baskının panel genişliğine oranı |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Açık renk çantada koyu baskı, koyu çantada tek renk açık baskı daha gerçekçi durur.

## Varyasyonlar

Prompt'un sonuna ekle:

- Omuzda: `carried on the shoulder of a person, cropped at chest`

## Örnek çıktılar

`ornekler/mk-bez-canta/` klasörüne kendi ürettiğimiz görselleri koy.
