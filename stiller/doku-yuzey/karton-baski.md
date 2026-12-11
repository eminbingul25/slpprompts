---
id: dy-karton-baski
baslik: Oluklu Karton Baskı
kategori: doku-yuzey
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [karton, ambalaj, doku]
durum: test-edilmedi
---

# Oluklu Karton Baskı

> Doğrudan oluklu kartona basılmış ham baskı.

## Prompt

```text
Print the attached artwork directly onto corrugated cardboard, keeping the design exactly. Ink partially absorbed with uneven coverage, flute lines faintly visible through the print, slightly rough cut edges showing the corrugation. The board lies flat on a {{ZEMIN}} surface, front view. Soft daylight. Raw, tactile packaging aesthetic, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/dy-karton-baski/` klasörüne kendi ürettiğimiz görselleri koy.
