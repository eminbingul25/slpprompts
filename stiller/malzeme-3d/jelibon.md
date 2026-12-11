---
id: mz-jelibon
baslik: Jelibon
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [gıda, şeker, eğlenceli]
durum: test-edilmedi
---

# Jelibon

> Yarı saydam, şeker tozlu jelibon dokusu.

## Prompt

```text
Transform the attached logo into a translucent gummy candy in {{ANA_RENK}}. Keep the exact outline; soft rounded edges, a slightly uneven surface with a light sugar dusting on top. Light glows through the thinner parts, a few tiny air bubbles trapped inside. The candy lies on a {{ZEMIN}} surface, seen from 30 degrees above, centered. Soft diffused light from above. Macro food-photography realism, shallow depth of field, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Şekersiz, parlak versiyon için `glossy, no sugar coating` yaz.

## Varyasyonlar

Prompt'un sonuna ekle:

- Ekşi: `coated in coarse sour sugar crystals`

## Örnek çıktılar

`ornekler/mz-jelibon/` klasörüne kendi ürettiğimiz görselleri koy.
