"""Stil dosyalarını tarar; katalog.json'u, README'deki katalog tablosunu ve
arayuz/index.html'i (arayuz/sablon.html + katalog verisi) yeniden üretir.

Kullanım:  python scripts/katalog.py
Ayrıca her prompt'taki {{DEGISKEN}}'lerin Değişkenler tablosunda tanımlı olduğunu denetler.
"""
import json
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
STILLER = KOK / "stiller"
README = KOK / "README.md"
BASLA, BITIR = "<!-- KATALOG:BASLA -->", "<!-- KATALOG:BITIR -->"

KATEGORI_ADLARI = {
    "mockup": "Mockup",
    "malzeme-3d": "Malzeme & 3D",
    "baski-efekt": "Baskı & Efekt",
    "doku-yuzey": "Doku & Yüzey",
    "isik-render": "Işık",
    "dijital-grafik": "Dijital Grafik",
}
ZORUNLU = ["id", "baslik", "kategori", "tur", "modeller", "oran", "etiketler", "durum"]


def ust_bilgi(metin, yol):
    m = re.match(r"---\n(.*?)\n---\n", metin, re.S)
    if not m:
        raise ValueError(f"{yol}: üst bilgi (---) bulunamadı")
    veri = {}
    for satir in m.group(1).splitlines():
        if not satir.strip():
            continue
        anahtar, _, deger = satir.partition(":")
        deger = deger.strip()
        if deger.startswith("[") and deger.endswith("]"):
            deger = [x.strip() for x in deger[1:-1].split(",") if x.strip()]
        veri[anahtar.strip()] = deger
    eksik = [k for k in ZORUNLU if k not in veri]
    if eksik:
        raise ValueError(f"{yol}: eksik alanlar: {', '.join(eksik)}")
    return veri


def prompt_al(metin):
    m = re.search(r"## Prompt\s*```text\n(.*?)\n```", metin, re.S)
    return m.group(1).strip() if m else ""


def bolum(metin, baslik):
    """'## baslik' ile bir sonraki '## ' arasındaki metni döndürür."""
    parca = metin.split(f"\n## {baslik}\n", 1)
    return parca[1].split("\n## ", 1)[0] if len(parca) == 2 else ""


def ayrintilar(metin):
    ozet = re.search(r"^> (.+)$", metin, re.M)
    degiskenler = [
        {"ad": ad, "varsayilan": v.strip(), "aciklama": a.strip()}
        for ad, v, a in re.findall(r"^\| `\{\{([A-Z0-9_]+)\}\}` \|([^|]*)\|([^|]*)\|", bolum(metin, "Değişkenler"), re.M)
    ]
    ipuclari = re.findall(r"^- (.+)$", bolum(metin, "İpuçları"), re.M)
    varyasyonlar = [
        {"etiket": e.strip(), "metin": m}
        for e, m in re.findall(r"^- ([^:`]+): `([^`]+)`", bolum(metin, "Varyasyonlar"), re.M)
    ]
    return {
        "ozet": ozet.group(1).strip() if ozet else "",
        "degiskenler": degiskenler,
        "ipuclari": ipuclari,
        "varyasyonlar": varyasyonlar,
    }


def arayuz_uret(kayitlar):
    sablon = KOK / "arayuz" / "sablon.html"
    if not sablon.exists():
        return
    veri = json.dumps(kayitlar, ensure_ascii=False).replace("</", "<\\/")
    html = sablon.read_text(encoding="utf-8").replace("/*KATALOG*/[]", veri)
    (KOK / "arayuz" / "index.html").write_text(html, encoding="utf-8", newline="\n")


def denetle(metin, prompt, yol):
    kullanilan = set(re.findall(r"\{\{([A-Z0-9_]+)\}\}", prompt))
    tablo = metin.split("## Değişkenler", 1)[-1].split("\n## ", 1)[0]
    tanimli = set(re.findall(r"`\{\{([A-Z0-9_]+)\}\}`", tablo))
    hatalar = []
    if kullanilan - tanimli:
        hatalar.append(f"{yol}: tabloda olmayan değişken: {sorted(kullanilan - tanimli)}")
    if tanimli - kullanilan:
        hatalar.append(f"{yol}: prompt'ta kullanılmayan değişken: {sorted(tanimli - kullanilan)}")
    return hatalar


def main():
    kayitlar, hatalar, idler = [], [], set()
    for yol in sorted(STILLER.rglob("*.md")):
        goreli = yol.relative_to(KOK).as_posix()
        metin = yol.read_text(encoding="utf-8")
        try:
            ub = ust_bilgi(metin, goreli)
        except ValueError as e:
            hatalar.append(str(e))
            continue
        if ub["id"] in idler:
            hatalar.append(f"{goreli}: tekrar eden id {ub['id']}")
        idler.add(ub["id"])
        if ub["kategori"] != yol.parent.name:
            hatalar.append(f"{goreli}: kategori '{ub['kategori']}' klasörle uyuşmuyor")
        prompt = prompt_al(metin)
        if not prompt:
            hatalar.append(f"{goreli}: ```text prompt bloğu yok")
        hatalar += denetle(metin, prompt, goreli)
        ub["dosya"] = goreli
        ub["prompt"] = prompt
        ub.update(ayrintilar(metin))
        kayitlar.append(ub)

    if hatalar:
        print("\n".join(hatalar), file=sys.stderr)
        sys.exit(1)

    (KOK / "katalog.json").write_text(
        json.dumps(kayitlar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )

    satirlar = [f"Toplam **{len(kayitlar)}** stil.", ""]
    for kat, ad in KATEGORI_ADLARI.items():
        grup = [k for k in kayitlar if k["kategori"] == kat]
        if not grup:
            continue
        satirlar += [f"### {ad} ({len(grup)})", "", "| Stil | Etiketler | Oran | Durum |", "|---|---|---|---|"]
        for k in grup:
            satirlar.append(
                f"| [{k['baslik']}]({k['dosya']}) | {', '.join(k['etiketler'])} | {k['oran']} | {k['durum']} |"
            )
        satirlar.append("")

    readme = README.read_text(encoding="utf-8")
    once, _, kalan = readme.partition(BASLA)
    _, _, sonra = kalan.partition(BITIR)
    README.write_text(f"{once}{BASLA}\n{chr(10).join(satirlar)}{BITIR}{sonra}", encoding="utf-8", newline="\n")
    arayuz_uret(kayitlar)
    print(f"{len(kayitlar)} stil kataloglandı.")


if __name__ == "__main__":
    main()
