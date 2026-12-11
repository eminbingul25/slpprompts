---
id: be-halftone-nokta
baslik: Halftone Nokta
kategori: baski-efekt
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [halftone, baskı, retro]
durum: test-edilmedi
---

# Halftone Nokta

> Tonları yuvarlak baskı noktalarına çeviren iki renkli efekt.

## Prompt

```text
Re-render the attached image as a halftone print. Keep the composition and subject exactly. Convert all tones into round halftone dots on a {{IZGARA}} grid angled at 45 degrees; dark areas with large merging dots, highlights with tiny dots. Two colors only: {{ANA_RENK}} ink on {{KAGIT_RENGI}} paper. Slight ink spread and imperfect registration at the dot edges. Flat front view, full frame, no extra elements. Crisp, high resolution.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{IZGARA}}` | coarse, clearly visible | Nokta ızgarasının sıklığı |
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{KAGIT_RENGI}}` | off-white | Kağıt rengi |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Portre ve ürün fotoğraflarında en iyi sonuç; detaylı manzaralarda ızgarayı sıklaştır.

## Varyasyonlar

Prompt'un sonuna ekle:

- CMYK: `four-color CMYK halftone with rosette pattern`
- Çizgi: `line screen instead of dots`

## Örnek çıktılar

`ornekler/be-halftone-nokta/` klasörüne kendi ürettiğimiz görselleri koy.
