---
id: mk-kitap-kapagi
baslik: Ciltli Kitap
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [yayın, kitap, kapak]
durum: test-edilmedi
---

# Ciltli Kitap

> Hafif döndürülmüş, ayakta duran ciltli kitap.

## Prompt

```text
Photorealistic mockup of a hardcover book standing upright, turned about 15 degrees, on a {{ZEMIN}} surface. The attached artwork is the front cover, reproduced exactly and filling the cover edge to edge, with a matte laminate finish. Visible spine thickness of {{SIRT}} with a subtle cloth texture on the spine. Eye-level view, book centered. Soft key light from the left, gentle shadow to the right. Minimal publishing product shot, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |
| `{{SIRT}}` | 3 cm | Sırt kalınlığı |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Kapak tasarımını 2:3 oranında hazırla.

## Varyasyonlar

Prompt'un sonuna ekle:

- Açık sayfa: `book lying open, showing the spread`

## Örnek çıktılar

`ornekler/mk-kitap-kapagi/` klasörüne kendi ürettiğimiz görselleri koy.
