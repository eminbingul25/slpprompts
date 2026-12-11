---
id: mk-kartvizit-yigini
baslik: Kartvizit Yığını
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 4:3
etiketler: [kartvizit, kurumsal kimlik, kırtasiye]
durum: test-edilmedi
---

# Kartvizit Yığını

> Üstteki kartta tasarımın göründüğü, kalınlığı belli bir kartvizit destesi.

## Prompt

```text
Photorealistic mockup of a neat stack of {{ADET}} business cards (85 x 55 mm) on a {{ZEMIN}} surface. The top card shows the attached design printed exactly as provided - same layout, type and colors - aligned to the card edges with a small safe margin. {{KAGIT}} stock with visible thickness along the stack edges. Top-down view rotated about 12 degrees, cards slightly offset to show depth. Single soft overhead light, subtle contact shadow. Minimal composition, the stack occupies the center third of the frame. Ultra-sharp product photography, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ADET}}` | 40 | Destedeki kart sayısı |
| `{{KAGIT}}` | uncoated 600 gsm cotton | Kağıt türü |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Ön ve arka yüzü birlikte göstermek için tasarımı yan yana iki kart olarak ekleyip `one card flipped showing the back` ekle.

## Varyasyonlar

Prompt'un sonuna ekle:

- Folyo baskı: `logo in hot-foil gold`
- Kabartma: `blind debossed logo`

## Örnek çıktılar

`ornekler/mk-kartvizit-yigini/` klasörüne kendi ürettiğimiz görselleri koy.
