---
id: mz-dikenli-tel-krom
baslik: Dikenli Telli Krom
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [krom, dikenli tel, agresif, 3D logo]
durum: test-edilmedi
---

# Dikenli Telli Krom

> Krom objenin etrafına sıkıca sarılmış dikenli tel; sert, agresif görünüm.

## Prompt

```text
Turn the attached logo into a polished chrome 3D object tightly wrapped in {{TEL}} barbed wire. Keep the logo's silhouette and letterforms readable under the wire; the wire coils around the shape several times in uneven loops, twisted double strands with sharp four-point barbs, some barbs pressing into the surface and leaving small dents. Mirror chrome reflecting a dark studio. The object floats centered on a {{ZEMIN}} background, front view with a slight tilt. Hard key light from above with crisp specular highlights on both wire and body. High-detail 3D render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{TEL}}` | chrome | Telin malzemesi (ör. rusty steel, black matte) |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- Logo yerine küre ya da top gibi basit bir formla dene: `a chrome sphere wrapped in…`.

## Varyasyonlar

Prompt'un sonuna ekle:

- Renkli gövde: `glossy yellow plastic body instead of chrome`

## Örnek çıktılar

`ornekler/mz-dikenli-tel-krom/` klasörüne kendi ürettiğimiz görselleri koy.
