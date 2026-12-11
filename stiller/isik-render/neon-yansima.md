---
id: is-neon-yansima
baslik: Neon Yansıma
kategori: isik-render
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [ışık, neon, gece, siberpunk]
durum: test-edilmedi
---

# Neon Yansıma

> İki renkli neon ışık, parlak zeminde yansıma.

## Prompt

```text
Relight the attached product photo with colored neon lighting. Keep the product, its labels and the angle exactly. {{RENK_1}} light from the left and {{RENK_2}} light from the right, mixing on the front surfaces, with colored reflections on glossy parts. Dark {{ZEMIN}} background with a faint haze, and a glossy reflective floor showing a soft mirror image. Night-time advertising mood, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{RENK_1}}` | hot pink | Sol ışık |
| `{{RENK_2}}` | electric cyan | Sağ ışık |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/is-neon-yansima/` klasörüne kendi ürettiğimiz görselleri koy.
