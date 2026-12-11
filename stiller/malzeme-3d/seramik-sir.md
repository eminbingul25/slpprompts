---
id: mz-seramik-sir
baslik: Sırlı Seramik
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [seramik, el yapımı, obje]
durum: test-edilmedi
---

# Sırlı Seramik

> Sırı girintilerde biriken el yapımı seramik.

## Prompt

```text
Turn the attached logo into a glazed ceramic object. Exact silhouette, rounded edges, about 2 cm thick. {{SIR}} glaze pooling slightly thicker in the recesses, tiny pinholes and a hint of crackle. Bare unglazed clay visible along the base edge. Standing on a {{ZEMIN}} surface, front view with a slight tilt. Soft studio light with a single specular highlight. Handcrafted ceramic product shot, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{SIR}}` | glossy cobalt blue | Sır rengi ve parlaklığı |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Mat: `matte speckled stoneware glaze`

## Örnek çıktılar

`ornekler/mz-seramik-sir/` klasörüne kendi ürettiğimiz görselleri koy.
