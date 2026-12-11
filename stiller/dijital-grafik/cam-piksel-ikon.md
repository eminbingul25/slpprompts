---
id: dg-cam-piksel-ikon
baslik: Cam Piksel İkon
kategori: dijital-grafik
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [ikon, piksel, cam, arayüz]
durum: test-edilmedi
---

# Cam Piksel İkon

> Piksel ikonun her pikselini küçük bir cam küpe çevirir.

## Prompt

```text
Recreate the attached icon as a 3D pixel-art icon built from small glass cubes. Keep the icon's pixel layout and colors; every pixel is a separate {{KUP}} glass cube with slightly rounded edges, tinted in the original color, aligned on a tight grid. Light refracts through the cubes and casts soft colored shadows on the surface. The icon is centered on a {{ZEMIN}} background, front view with a slight three-quarter tilt. Soft studio lighting, clean UI-asset render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{KUP}}` | semi-transparent frosted | Küplerin cam tipi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Girdi olarak 16x16 ya da 32x32 piksel bir ikon ver; detaylı logolarda grid dağılır.

## Örnek çıktılar

`ornekler/dg-cam-piksel-ikon/` klasörüne kendi ürettiğimiz görselleri koy.
