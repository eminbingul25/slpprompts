---
id: mz-buzlu-cam
baslik: Buzlu Cam
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [cam, premium, 3D logo]
durum: test-edilmedi
---

# Buzlu Cam

> Arkadan ışıklı, kenarları parlayan kalın buzlu cam blok.

## Prompt

```text
Recreate the attached logo as a thick piece of frosted glass. Exact silhouette and proportions, about 2 cm thick, polished clear edges with frosted faces. Light passes through and refracts, the edges catch bright {{ISIK_RENGI}} highlights. Backlit from behind with a soft gradient, on a {{ZEMIN}} background, front view with a slight tilt. A soft caustic glow on the surface below. Minimal premium 3D render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ISIK_RENGI}}` | cool white | Kenar ışığının rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Koyu zemin cam kenarlarını daha belirgin yapar.

## Varyasyonlar

Prompt'un sonuna ekle:

- Renkli cam: `tinted amber glass`

## Örnek çıktılar

`ornekler/mz-buzlu-cam/` klasörüne kendi ürettiğimiz görselleri koy.
