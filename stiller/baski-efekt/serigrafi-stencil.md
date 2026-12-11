---
id: be-serigrafi-stencil
baslik: Serigrafi Stencil
kategori: baski-efekt
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [serigrafi, posterize, baskı]
durum: test-edilmedi
---

# Serigrafi Stencil

> Düz renk katmanlarına indirgenmiş elle baskı görünümü.

## Prompt

```text
Re-render the attached image as a {{KAT}}-layer screenprint. Keep the subject and composition. Simplify everything into flat posterized shapes with no gradients, using the colors {{RENKLER}}. Thick opaque ink with slight edge bleed, small pinholes, uneven squeegee texture and minor misregistration between layers. On {{KAGIT_RENGI}} poster paper, flat front view.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{KAT}}` | 3 | Renk katmanı sayısı |
| `{{RENKLER}}` | black, signal red and cream | Kullanılacak renkler |
| `{{KAGIT_RENGI}}` | cream | Kağıt rengi |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/be-serigrafi-stencil/` klasörüne kendi ürettiğimiz görselleri koy.
