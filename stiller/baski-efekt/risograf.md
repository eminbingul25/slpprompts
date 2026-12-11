---
id: be-risograf
baslik: Risograf
kategori: baski-efekt
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [risograf, baskı, zine]
durum: test-edilmedi
---

# Risograf

> İki renkli, kayık baskılı, grenli risograf görünümü.

## Prompt

```text
Re-render the attached image as a two-color risograph print. Keep the composition exactly. Separate the tones into {{RENK_1}} and {{RENK_2}} layers, each with a grainy stochastic texture; the layers are slightly misregistered (1-2 mm offset), creating an overprint color where they overlap. Uneven ink coverage, faint drum marks, soft paper tooth on {{KAGIT_RENGI}} stock. Flat scan, full frame.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{RENK_1}}` | fluorescent pink | Birinci mürekkep |
| `{{RENK_2}}` | teal | İkinci mürekkep |
| `{{KAGIT_RENGI}}` | natural cream | Kağıt rengi |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/be-risograf/` klasörüne kendi ürettiğimiz görselleri koy.
