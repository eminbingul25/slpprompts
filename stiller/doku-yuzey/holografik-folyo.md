---
id: dy-holografik-folyo
baslik: Holografik Folyo
kategori: doku-yuzey
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [holografik, folyo, y2k, doku]
durum: test-edilmedi
---

# Holografik Folyo

> Gökkuşağı yansımalı, kırınım desenli folyo baskı.

## Prompt

```text
Print the attached artwork on holographic foil paper, keeping the design and layout exactly. Rainbow iridescent shimmer shifts across {{FOLYO_ALANI}}, with a fine linear diffraction pattern. The sheet lies flat with a gentle curl on one edge catching a bright highlight. Front view, centered on a {{ZEMIN}} background. Hard studio light to make the foil sparkle. High detail, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{FOLYO_ALANI}}` | the unprinted areas (printed areas stay opaque) | Folyonun görüneceği yer |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/dy-holografik-folyo/` klasörüne kendi ürettiğimiz görselleri koy.
