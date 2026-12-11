---
id: mz-mermer-oyma
baslik: Mermer Oyma
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [taş, mermer, lüks, heykel]
durum: test-edilmedi
---

# Mermer Oyma

> Tek blok taştan oyulmuş, damarlı obje.

## Prompt

```text
Carve the attached logo out of a single block of {{TAS}}. Keep the exact silhouette and proportions; about 3 cm deep, crisp chiselled edges with tiny chips, natural veining flowing across the surface. Polished front face, honed sides. Standing upright on a {{ZEMIN}} plinth, three-quarter view at 20 degrees. Raking side light that reveals the carved depth, soft shadow. Museum-object realism, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{TAS}}` | white Carrara marble with grey veins | Taş türü |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Siyah mermer: `black Marquina marble with white veins`
- Traverten: `porous travertine`

## Örnek çıktılar

`ornekler/mz-mermer-oyma/` klasörüne kendi ürettiğimiz görselleri koy.
