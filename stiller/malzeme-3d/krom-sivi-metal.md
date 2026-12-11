---
id: mz-krom-sivi-metal
baslik: Sıvı Krom
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [krom, metal, 3D logo, y2k]
durum: test-edilmedi
---

# Sıvı Krom

> Logoyu ayna gibi parlayan, akışkan yüzeyli krom bir objeye çevirir.

## Prompt

```text
Turn the attached logo into a solid 3D object made of liquid chrome. Keep the logo's exact silhouette, proportions and letterforms; extrude it to a rounded, slightly inflated thickness with soft bevelled edges. Mirror-polished chrome with a smooth liquid flow across the surface, reflecting a {{YANSIMA}}. The object floats centered, turned 15 degrees, on a {{ZEMIN}} background. High-contrast studio lighting with strong specular highlights and deep black reflections. Realistic 3D render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{YANSIMA}}` | dark studio with two white strip lights | Kromun yansıttığı ortam |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Renkli krom için yansımaya renk ver: `reflecting a magenta and cyan gradient sky`.

## Varyasyonlar

Prompt'un sonuna ekle:

- Dikenli: `with sharp tribal spikes growing from the edges`

## Örnek çıktılar

`ornekler/mz-krom-sivi-metal/` klasörüne kendi ürettiğimiz görselleri koy.
