# Yerleştirme Yardımcısı

Tasarımın oranı mockup'ın baskı alanına uymuyorsa (ör. kare logo → yatay billboard), model tasarımı ezer ya da keser. Önce bu yardımcıyla tasarımı baskı alanına uyarla, sonra mockup prompt'unu çalıştır.

## ChatGPT / GPT Image için

Tasarımını ekle ve şunu yapıştır:

```text
I will place the attached artwork on a {{OBJE}} mockup. Its print area has an aspect ratio of {{ORAN}}.
Rework the artwork so it fits that print area without stretching or cropping any element:
- keep every element, its shape and its colors exactly;
- re-arrange, re-scale or add padding only where needed;
- fill any padding with {{DOLGU}};
- keep all text fully legible and at least {{GUVENLI_PAY}} away from the edges.
Return a single flat image at exactly {{ORAN}}, with no mockup, shadow or background scene.
```

| Değişken | Örnek | Açıklama |
|---|---|---|
| `{{OBJE}}` | roadside billboard | Hangi mockup'a gidecek |
| `{{ORAN}}` | 3:1 | Baskı alanının oranı |
| `{{DOLGU}}` | the artwork's background color | Boş alanın dolgusu |
| `{{GUVENLI_PAY}}` | 5% of the width | Kenarlardan güvenli boşluk |

## Hazır oranlar

| Mockup | Baskı alanı oranı |
|---|---|
| Afiş (A serisi) | 1:1.41 (dikey) |
| Kartvizit | 85:55 (≈ 1.55:1) |
| Billboard | 3:1 |
| Kitap kapağı | 2:3 |
| İçecek kutusu (açılım) | ≈ 2.5:1 |
| Kahve bardağı (ön yüz) | ≈ 1:1 |
