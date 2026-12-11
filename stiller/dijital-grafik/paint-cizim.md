---
id: dg-paint-cizim
baslik: Eski Paint Çizimi
kategori: dijital-grafik
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [piksel, naif, retro, eğlenceli]
durum: test-edilmedi
---

# Eski Paint Çizimi

> Eski bir boyama programında fareyle çizilmiş gibi naif görünüm.

## Prompt

```text
Redraw the attached image as if it were made in an old default desktop paint program with a mouse. Keep the subject and composition recognizable. Wobbly hand-drawn pixel lines, flat bucket-fill colors from a basic {{PALET}} palette, aliased jagged edges, small fill leaks through gaps, a simple spray-can texture in a few areas. No gradients, no anti-aliasing. White canvas, full frame, naive and charming.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{PALET}}` | 16-color | Renk paleti |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/dg-paint-cizim/` klasörüne kendi ürettiğimiz görselleri koy.
