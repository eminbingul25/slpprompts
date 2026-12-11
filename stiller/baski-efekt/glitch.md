---
id: be-glitch
baslik: Veri Bozulması (Glitch)
kategori: baski-efekt
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [glitch, dijital, bozulma]
durum: test-edilmedi
---

# Veri Bozulması (Glitch)

> Kontrollü dijital bozulma: kayma, kanal ayrışması, piksel sürüklenmesi.

## Prompt

```text
Apply a data-corruption glitch effect to the attached image. Keep the overall composition recognizable. Horizontal slice displacement in random bands, an RGB channel split of a few pixels, blocky compression artifacts and smeared pixel-sort streaks running {{YON}}, affecting about {{YOGUNLUK}} of the image; the rest stays clean. Digital screen aesthetic, full frame, sharp.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{YON}}` | vertically | Piksel sürüklenme yönü |
| `{{YOGUNLUK}}` | 30% | Bozulan alan oranı |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Örnek çıktılar

`ornekler/be-glitch/` klasörüne kendi ürettiğimiz görselleri koy.
