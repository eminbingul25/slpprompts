---
id: mk-sticker
baslik: Kesimli Sticker
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [sticker, merch, dijital baskı]
durum: test-edilmedi
---

# Kesimli Sticker

> Beyaz kenarlı, yarısı soyulmuş vinil sticker.

## Prompt

```text
Photorealistic mockup of a die-cut vinyl sticker of the attached artwork, reproduced exactly with a {{KENAR}} white border following its outline. The sticker is half-peeled from its glossy backing sheet, one corner curling up and casting a soft shadow. Glossy laminate with subtle highlight streaks. Placed on a {{ZEMIN}} surface, top-down view, sticker centered. Single soft light from the upper right. Clean, playful merch product shot, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{KENAR}}` | 3 mm | Beyaz kesim payı |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Şeffaf zeminli PNG kullan; aksi halde kesim çizgisi kare çıkar.

## Varyasyonlar

Prompt'un sonuna ekle:

- Laptopta: `stuck on the lid of a laptop`
- Holo: `holographic vinyl`

## Örnek çıktılar

`ornekler/mk-sticker/` klasörüne kendi ürettiğimiz görselleri koy.
