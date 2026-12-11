---
id: mk-kargo-kutusu
baslik: Oluklu Kargo Kutusu
kategori: mockup
tur: mockup
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [ambalaj, e-ticaret, karton]
durum: test-edilmedi
---

# Oluklu Kargo Kutusu

> Tek renk flekso baskılı kraft kutu; e-ticaret ambalajı.

## Prompt

```text
Photorealistic mockup of a corrugated shipping box in {{KUTU_RENGI}}, closed with paper tape, sitting at a three-quarter angle on a {{ZEMIN}} floor. The attached artwork is printed in one-color {{ANA_RENK}} flexo ink on the large front face, reproduced exactly, with slight ink absorption into the cardboard. Visible flute edges, subtle scuffs on the corners. Camera about 30 degrees above, three-quarter view showing the front and top. Soft overhead light, natural contact shadow. Honest, tactile e-commerce packaging shot, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{KUTU_RENGI}}` | natural kraft brown | Karton rengi |
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
2. Tasarımını ekle (PNG; mümkünse şeffaf zemin, en az 1500 px).
3. Nano Banana Pro / Nano Banana 2 / GPT Image ile üret.
4. Tasarımın oranı baskı alanına uymuyorsa önce [yerleştirme yardımcısı](../../araclar/yerlestirme-yardimcisi.md) ile uyarla.

## İpuçları

- Tek renkli, çizgisel logolar flekso baskıda en inandırıcı sonucu verir.

## Varyasyonlar

Prompt'un sonuna ekle:

- Açık kutu: `lid open, tissue paper inside`

## Örnek çıktılar

`ornekler/mk-kargo-kutusu/` klasörüne kendi ürettiğimiz görselleri koy.
