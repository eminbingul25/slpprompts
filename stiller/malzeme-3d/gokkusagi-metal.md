---
id: mz-gokkusagi-metal
baslik: Gökkuşağı Metal
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [metal, iridesan, y2k, 3D logo]
durum: test-edilmedi
---

# Gökkuşağı Metal

> Açıya göre renk değiştiren, ısıl renkli anodize titanyum.

## Prompt

```text
Turn the attached logo into a solid 3D object made of iridescent anodized titanium. Keep the logo's exact silhouette, proportions and letterforms; rounded bevelled edges and a moderate thickness. The surface shifts through {{RENK_GECISI}} heat-tint colors depending on the viewing angle, with a fine brushed grain and sharp mirror highlights along the edges. Floating centered, turned about 20 degrees, on a {{ZEMIN}} background. Dark studio with soft overhead light and two side strip lights that bring out the color shift. Realistic 3D render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{RENK_GECISI}}` | violet, blue, gold and magenta | Renk geçişi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Figür ya da oyuncak gibi dolu formlarda da çalışır: `Turn the attached figure into…` diye başla.

## Varyasyonlar

Prompt'un sonuna ekle:

- Dikenli tel ekle: `wrapped in iridescent barbed wire`

## Örnek çıktılar

`ornekler/mz-gokkusagi-metal/` klasörüne kendi ürettiğimiz görselleri koy.
