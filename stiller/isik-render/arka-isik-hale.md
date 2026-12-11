---
id: is-arka-isik-hale
baslik: Arka Işık Halesi
kategori: isik-render
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [ışık, dramatik, ürün]
durum: test-edilmedi
---

# Arka Işık Halesi

> Ürünün arkasından güçlü ışık; parlayan hale ve kenar ışığı.

## Prompt

```text
Relight the attached product photo with a dramatic backlight. Keep the product, its shape, colors, labels and the camera angle exactly; change only the lighting and background. Place a strong {{ISIK_RENGI}} light directly behind the product, creating a glowing halo and a bright rim along its silhouette, while the front falls into soft shadow with just enough fill to keep details visible. {{ZEMIN}} background with a radial glow behind the object. Cinematic, high contrast, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ISIK_RENGI}}` | warm white | Arka ışığın rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/is-arka-isik-hale/` klasörüne kendi ürettiğimiz görselleri koy.
