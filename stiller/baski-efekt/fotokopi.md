---
id: be-fotokopi
baslik: Fotokopi
kategori: baski-efekt
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [fotokopi, zine, punk, grunge]
durum: test-edilmedi
---

# Fotokopi

> Defalarca çoğaltılmış, kirli, sert kontrastlı fotokopi.

## Prompt

```text
Re-render the attached image as a gritty black-and-white photocopy, degraded over several generations. Keep the composition. Crushed blacks, blown-out highlights, toner speckles, streaks from dirty glass, slightly skewed edges and a hard shadow line along one side. Printed on {{KAGIT_RENGI}} paper. Flat scan, full frame, zine / punk flyer aesthetic.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{KAGIT_RENGI}}` | cheap white copy | Kağıt türü / rengi |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Renkli kağıt: `printed on fluorescent yellow paper`

## Örnek çıktılar

`ornekler/be-fotokopi/` klasörüne kendi ürettiğimiz görselleri koy.
