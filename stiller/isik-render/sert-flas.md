---
id: is-sert-flas
baslik: Sert Flaş
kategori: isik-render
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [ışık, flaş, editoryal, moda]
durum: test-edilmedi
---

# Sert Flaş

> Doğrudan flaşla çekilmiş editoryal enstantane hissi.

## Prompt

```text
Relight the attached product photo as a direct on-camera flash snapshot. Keep the product, its colors, labels and the angle exactly. Hard frontal flash, a crisp dark shadow cast directly behind and slightly below the object, bright specular hotspots, slightly blown highlights and darker falloff towards the edges. Background: {{ZEMIN}}. Raw editorial snapshot look, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ZEMIN}}` | plain off-white wall | Arka plan |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/is-sert-flas/` klasörüne kendi ürettiğimiz görselleri koy.
