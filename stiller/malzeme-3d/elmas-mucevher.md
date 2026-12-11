---
id: mz-elmas-mucevher
baslik: Elmas Mücevher
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [mücevher, elmas, lüks, 3D logo]
durum: test-edilmedi
---

# Elmas Mücevher

> Logoyu tamamen pırlanta taşlı bir mücevhere çevirir.

## Prompt

```text
Turn the attached logo into a piece of fine jewelry: {{METAL}} fully set with pave diamonds. Keep the silhouette and letterforms exact; tiny round brilliant-cut stones in tight rows following the shape, each held by small prongs, with a polished metal rim along the outline. Strong dispersion sparkle and rainbow fire in the stones. Floating centered on a {{ZEMIN}} background, front view with a slight tilt. Jewelry-studio lighting: small hard lights for sparkle, soft fill. Macro luxury product render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{METAL}}` | white gold | Metal (ör. yellow gold, rose gold) |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Renkli taş: `set with emeralds instead of diamonds`
- Kolye: `hanging on a thin chain`

## Örnek çıktılar

`ornekler/mz-elmas-mucevher/` klasörüne kendi ürettiğimiz görselleri koy.
