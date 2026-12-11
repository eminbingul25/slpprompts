---
id: dg-gradyan
baslik: Yumuşak Gradyan
kategori: dijital-grafik
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [gradyan, soyut, afiş, arka plan]
durum: test-edilmedi
---

# Yumuşak Gradyan

> Görseli bulanık, grenli renk alanlarına çeviren soyut gradyan.

## Prompt

```text
Re-render the attached image as a soft gradient abstraction. Keep the main shapes and composition only as blurred color fields. Smooth, heavily blurred gradients in {{RENKLER}}, subtle film grain over the whole image, soft glowing edges and no hard lines. Dreamy, ambient poster look, full frame.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{RENKLER}}` | electric blue, warm orange and soft pink | Gradyan renkleri |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Sunum arka planı ve afiş zemini olarak da kullanılabilir.

## Örnek çıktılar

`ornekler/dg-gradyan/` klasörüne kendi ürettiğimiz görselleri koy.
