---
id: dy-afis-yapistirma
baslik: Sokak Afişi Yapıştırma
kategori: doku-yuzey
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [kağıt, sokak, afiş, doku]
durum: test-edilmedi
---

# Sokak Afişi Yapıştırma

> Tutkalla duvara yapıştırılmış, dalgalanmış sokak afişi.

## Prompt

```text
Give the attached artwork the look of a street poster pasted up with wheatpaste, keeping its design, colors and layout exactly. The poster is pasted onto a {{YUZEY}}: paper soaked with glue, wrinkled in soft diagonal waves, the wall texture faintly showing through, small air pockets and a torn lower corner. Slight color fading from the sun. Flat front view, artwork centered with a thin margin of wall visible. Natural overcast light, documentary realism, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{YUZEY}}` | rough plaster wall | Afişin yapıştığı yüzey |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Katmanlı: `pasted over older torn posters`

## Örnek çıktılar

`ornekler/dy-afis-yapistirma/` klasörüne kendi ürettiğimiz görselleri koy.
