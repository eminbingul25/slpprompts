---
id: be-blueprint
baslik: Teknik Çizim (Blueprint)
kategori: baski-efekt
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: kaynak
etiketler: [blueprint, teknik çizim, çizgi]
durum: test-edilmedi
---

# Teknik Çizim (Blueprint)

> Konuyu ölçü oklu mühendislik çizimine çevirir.

## Prompt

```text
Redraw the attached subject as a technical blueprint. Keep its proportions and pose. Thin {{CIZGI_RENGI}} line drawing on a {{ZEMIN}} background, with construction lines, section hatching, dimension arrows and small annotation labels (they do not need to be readable). A faint measurement grid behind. Orthographic front view, centered, engineering drawing style, crisp vector-like lines.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{CIZGI_RENGI}}` | white | Çizgi rengi |
| `{{ZEMIN}}` | Prussian blue | Arka plan |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Patlatılmış: `exploded view, parts separated along an axis`

## Örnek çıktılar

`ornekler/be-blueprint/` klasörüne kendi ürettiğimiz görselleri koy.
