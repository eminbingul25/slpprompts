---
id: is-pencere-golgesi
baslik: Pencere Gölgesi
kategori: isik-render
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [ışık, gün ışığı, lifestyle]
durum: test-edilmedi
---

# Pencere Gölgesi

> Pencereden süzülen ikindi güneşi ve sert gölge deseni.

## Prompt

```text
Relight the attached product photo with warm late-afternoon sun coming through a window. Keep the product, its colors and the angle exactly. A sharp {{GOLGE}} shadow pattern falls across the product and the surface; warm golden sunlight, cool soft shadows. Background: a plain {{ZEMIN}} wall. Calm lifestyle mood, natural realism, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{GOLGE}}` | window-frame grid | Gölge deseni (ör. palm leaves, blinds) |
| `{{ZEMIN}}` | warm beige plaster | Duvar |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/is-pencere-golgesi/` klasörüne kendi ürettiğimiz görselleri koy.
