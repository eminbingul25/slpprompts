---
id: be-tek-bit-dither
baslik: 1-Bit Dither
kategori: baski-efekt
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [piksel, dither, dijital, retro]
durum: test-edilmedi
---

# 1-Bit Dither

> Gri ton olmadan, sadece iki renkli piksel deseni.

## Prompt

```text
Convert the attached image into a 1-bit dithered graphic. Keep the subject and composition. Only two colors: {{ON_RENK}} pixels on a {{ZEMIN}} background, no grey values. Express gradients with an ordered Bayer dither pattern; visible square pixels at a low resolution of about {{GENISLIK}} pixels wide, scaled up with hard edges. Flat, full frame, no blur.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ON_RENK}}` | pure white | Piksel rengi |
| `{{ZEMIN}}` | pure black | Arka plan |
| `{{GENISLIK}}` | 320 | Sanal çözünürlük (küçük = daha iri piksel) |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Organik: `error-diffusion dithering instead of ordered`

## Örnek çıktılar

`ornekler/be-tek-bit-dither/` klasörüne kendi ürettiğimiz görselleri koy.
