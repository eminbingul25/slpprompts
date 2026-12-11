---
id: dy-yirtik-kenar
baslik: Yırtık Kenar
kategori: doku-yuzey
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [kağıt, yırtık, kolaj]
durum: test-edilmedi
---

# Yırtık Kenar

> Lifli yırtık kenarlı kalın kağıt, altında gölge.

## Prompt

```text
Show the attached artwork printed on a sheet of {{KAGIT_TURU}} with a torn edge along the {{KENAR}}. Keep the design exactly. A rough fibrous tear revealing the white paper core, layered over a {{ZEMIN}} background with a soft drop shadow under the torn flap. Flat front view, centered. Soft studio light, macro-level paper detail, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{KAGIT_TURU}}` | thick matte poster paper | Kağıt |
| `{{KENAR}}` | right side | Yırtılan kenar |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/dy-yirtik-kenar/` klasörüne kendi ürettiğimiz görselleri koy.
