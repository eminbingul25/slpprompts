---
id: dg-low-poly
baslik: Low-Poly 3D
kategori: dijital-grafik
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [low-poly, 3D, retro oyun]
durum: test-edilmedi
---

# Low-Poly 3D

> Konuyu düz gölgeli, üçgen yüzeyli düşük poligon modele çevirir.

## Prompt

```text
Re-render the attached subject as a low-poly 3D model. Keep the subject's pose, proportions and colors. Flat-shaded triangular facets, about {{POLIGON}} polygons in total, visible hard edges, each facet a single solid color. Simple matte material, no textures. Centered on a {{ZEMIN}} background, three-quarter view. Soft directional light from the upper left so each facet reads as a different shade. Clean retro game-asset render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{POLIGON}}` | 300 | Poligon sayısı (az = daha kaba) |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/dg-low-poly/` klasörüne kendi ürettiğimiz görselleri koy.
