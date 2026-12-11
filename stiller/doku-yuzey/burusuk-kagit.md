---
id: dy-burusuk-kagit
baslik: Buruşturulup Açılmış Kağıt
kategori: doku-yuzey
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [kağıt, buruşuk, doku]
durum: test-edilmedi
---

# Buruşturulup Açılmış Kağıt

> Top yapılıp yeniden düzeltilmiş kağıt; yoğun kırışıklar.

## Prompt

```text
Show the attached artwork printed on paper that was crumpled into a ball and then flattened again. The design, colors and layout stay intact and readable. A dense network of sharp creases, small soft shadows in the folds, whitened ink cracks along the ridges. The sheet lies flat on a {{ZEMIN}} surface, top-down view, edges slightly lifted. Soft raking light from the left to reveal the creases. High detail, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Hafif: `only a few soft folds, folded in quarters`

## Örnek çıktılar

`ornekler/dy-burusuk-kagit/` klasörüne kendi ürettiğimiz görselleri koy.
