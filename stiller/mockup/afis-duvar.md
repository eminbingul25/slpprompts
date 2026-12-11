---
id: mk-afis-duvar
baslik: Duvarda Afiş
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:5
etiketler: [afiş, poster, sokak, kampanya]
durum: test-edilmedi
---

# Duvarda Afiş

> Tasarımı beton/sıva bir duvara yapıştırılmış büyük afiş olarak gösterir.

## Prompt

```text
Create a photorealistic mockup: the attached artwork printed as a {{AFIS_BOYU}} poster, pasted flat onto a {{DUVAR}} wall. Reproduce the artwork exactly - same layout, type, colors and proportions - filling the full poster area edge to edge. Thin uncoated poster paper with a faint paste sheen, slight bubbling near the corners, crisp printed edges. Straight-on frontal view, poster centered with generous wall space around it. Soft daylight from the upper left with gentle falloff across the wall. Muted, neutral wall tones so the print stays the hero. Photographic realism, 2K, sharp focus on the print.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{AFIS_BOYU}}` | A2 portrait | Afiş boyutu ve yönü |
| `{{DUVAR}}` | raw grey concrete | Duvar malzemesi |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Tasarımın oranı A2'ye (1:1.41) ne kadar yakınsa aktarım o kadar temiz olur.

## Varyasyonlar

Prompt'un sonuna ekle:

- Seri afiş: `three identical posters side by side in a row`
- Gece: `night, single street lamp from above`

## Örnek çıktılar

`ornekler/mk-afis-duvar/` klasörüne kendi ürettiğimiz görselleri koy.
