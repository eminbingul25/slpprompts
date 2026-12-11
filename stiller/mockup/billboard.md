---
id: mk-billboard
baslik: Yol Kenarı Billboard
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 16:9
etiketler: [açık hava, billboard, kampanya]
durum: test-edilmedi
---

# Yol Kenarı Billboard

> Sokak seviyesinden çekilmiş büyük reklam panosu.

## Prompt

```text
Photorealistic mockup of a large roadside billboard (landscape, 3:1 board) showing the attached artwork, reproduced exactly and filling the whole board. Printed vinyl with faint seams between panels, steel frame with a catwalk below and two downlights mounted on top. {{ZAMAN}} sky, low urban skyline silhouette at the bottom of the frame. Low-angle view from street level, billboard occupying the upper two-thirds. Realistic outdoor advertising photograph, natural color, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ZAMAN}}` | overcast dusk | Gökyüzü / saat |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Tasarımı 3:1 yatay hazırla; dikey tasarımlar billboard'a sığdırılırken bozulur.

## Varyasyonlar

Prompt'un sonuna ekle:

- Gece ışıklı: `night, downlights on, glowing print`

## Örnek çıktılar

`ornekler/mk-billboard/` klasörüne kendi ürettiğimiz görselleri koy.
