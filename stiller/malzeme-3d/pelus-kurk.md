---
id: mz-pelus-kurk
baslik: Peluş Kürk
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [peluş, tekstil, sıcak]
durum: test-edilmedi
---

# Peluş Kürk

> Yumuşak, doldurulmuş, tüylü obje.

## Prompt

```text
Turn the attached logo into a soft plush object covered in {{ANA_RENK}} faux fur. Keep the silhouette and letterforms recognizable; medium-length fibers follow the curvature of the shape and get fluffier along the edges. Puffy, stuffed volume. Centered, front view, resting on a {{ZEMIN}} background. Warm soft key light and a gentle rim light that defines the fur outline. Tactile 3D render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Uzun tüy harfleri okunmaz yapar; yazı varsa `short dense fur` kullan.

## Varyasyonlar

Prompt'un sonuna ekle:

- Teddy: `curly teddy-bear boucle fur`

## Örnek çıktılar

`ornekler/mz-pelus-kurk/` klasörüne kendi ürettiğimiz görselleri koy.
