---
id: mz-sisme-plastik
baslik: Şişme Plastik
kategori: malzeme-3d
tur: donusum
modeller: [Nano Banana Pro, Nano Banana 2, GPT Image]
oran: 1:1
etiketler: [şişme, plastik, oyuncak, 3D logo]
durum: test-edilmedi
---

# Şişme Plastik

> Havuz oyuncağı gibi şişirilmiş, dikiş izli parlak PVC.

## Prompt

```text
Turn the attached logo into an inflatable object made of glossy {{ANA_RENK}} PVC, like a pool toy. Keep the exact silhouette and keep any letters readable; all edges puffed and rounded, with welded seams running along the outline and a small air valve on one side. Slight pressure wrinkles where shapes meet. Front view, object centered, resting softly on a {{ZEMIN}} surface. Bright soft studio light with glossy highlights. Playful 3D product render, 2K.
```

## Değişkenler

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `{{ANA_RENK}}` | signal orange (#FF4D00) | Objenin ana rengi |
| `{{ZEMIN}}` | matte black (#0A0A0A) | Arka plan / zemin |

## Kullanım

1. Kaynak görseli / logoyu ekle (net, yüksek kontrastlı, sade zeminli).
2. Prompt'u kopyala, `{{...}}` değişkenlerini doldur.
3. Üret. Şekil ya da yazı bozulursa 'Keep ...' cümlesini prompt'un en başına taşı ve tekrar dene.

## İpuçları

- İnce yazılı logolarda harfler birbirine kaynayabilir; önce sadece amblemi dene.

## Varyasyonlar

Prompt'un sonuna ekle:

- Şeffaf: `transparent tinted PVC with visible inner seams`

## Örnek çıktılar

`ornekler/mz-sisme-plastik/` klasörüne kendi ürettiğimiz görselleri koy.
