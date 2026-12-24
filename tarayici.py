"""Sadece yerel, sentetik JSON yapılandırmalarını kontrol eder."""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MIN_PAROLA = 12  # Ders projesine ait örnek eşik, evrensel standart değil.
SEVIYELER = ("Critical", "High", "Medium", "Low")


def yukle(dosya):
    """JSON'u oku; eksik veya yanlış tipli alanı güvenli sayma."""
    with dosya.open(encoding="utf-8") as f:
        veri = json.load(f)
    if not isinstance(veri, dict) or veri.get("syntetik") is not True:
        raise ValueError("Yalnızca syntetik=true işaretli örnekler kabul edilir.")
    if not isinstance(veri.get("senaryo"), str) or not veri["senaryo"].strip():
        raise ValueError("senaryo boş olmayan bir metin olmalı.")
    alanlar = {
        "bucket": {"public": bool, "contains_personal_data": bool},
        "account": {"mfa": bool},
        "disk": {"encrypted": bool, "contains_personal_data": bool},
        "password_policy": {"min_length": int},
        "permissions": {"actions": list, "resources": list},
        "logging": {"enabled": bool},
    }
    for bolum, kurallar in alanlar.items():
        if not isinstance(veri.get(bolum), dict):
            raise ValueError(f"Eksik veya geçersiz bölüm: {bolum}")
        for alan, tip in kurallar.items():
            if type(veri[bolum].get(alan)) is not tip:
                raise ValueError(f"Geçersiz alan: {bolum}.{alan}")
    if veri["password_policy"]["min_length"] < 1:
        raise ValueError("Parola uzunluğu pozitif olmalı.")
    for alan in ("actions", "resources"):
        if any(not isinstance(x, str) or not x.strip()
               for x in veri["permissions"][alan]):
            raise ValueError(f"permissions.{alan} metin listesi olmalı.")
    return veri


def tara(veri):
    """Altı kuralın her biri için en fazla bir bulgu üret."""
    bulgular = []

    def ekle(kod, baslik, severity, kanit, oneri, kvkk_riski):
        bulgular.append({
            "rule_id": kod, "title": baslik, "severity": severity,
            "evidence": kanit, "recommendation": oneri,
            "kvkk_risk": kvkk_riski,
        })

    bucket = veri["bucket"]
    if bucket["public"]:
        kisisel = bucket["contains_personal_data"]
        ekle("R01", "Herkese açık bucket", "Critical" if kisisel else "High",
             "bucket.public = true",
             "Genel erişimi kapat; yalnızca gerekli rollere izin ver.",
             "Doğrudan" if kisisel else "Dolaylı")

    if not veri["account"]["mfa"]:
        ekle("R02", "MFA kapalı", "High", "account.mfa = false",
             "Çok faktörlü kimlik doğrulamayı etkinleştir.", "Dolaylı")

    disk = veri["disk"]
    if not disk["encrypted"]:
        ekle("R03", "Şifrelenmemiş disk", "High" if disk["contains_personal_data"] else "Medium",
             "disk.encrypted = false",
             "Disk ve yedeklerde şifreleme uygula; anahtar erişimini sınırla.",
             "Doğrudan" if disk["contains_personal_data"] else "Dolaylı")

    uzunluk = veri["password_policy"]["min_length"]
    if uzunluk < MIN_PAROLA:
        ekle("R04", "Zayıf parola politikası", "Medium",
             f"min_length = {uzunluk}; proje eşiği = {MIN_PAROLA}",
             f"Örnek eşik olarak en az {MIN_PAROLA} karakter uygula; MFA ile destekle.",
             "Dolaylı")

    izin = veri["permissions"]
    if any("*" in x for x in izin["actions"] + izin["resources"]):
        ekle("R05", "Gereğinden geniş yetki", "Critical",
             "actions veya resources joker karakter içeriyor",
             "Joker yetkiyi kaldır; gerekli işlem ve kaynakları tek tek tanımla.",
             "Dolaylı")

    if not veri["logging"]["enabled"]:
        ekle("R06", "Olay kaydı kapalı", "Low", "logging.enabled = false",
             "Erişim ve yönetim olaylarını güvenli biçimde kaydet ve izle.",
             "Dolaylı")
    return bulgular


def raporla(veri, bulgular, klasor, etiket):
    """Sonuçları JSON, CSV ve Markdown olarak kaydet."""
    sayilar = {s: 0 for s in SEVIYELER}
    for bulgu in bulgular:
        sayilar[bulgu["severity"]] += 1
    rapor = {"scenario": veri["senaryo"], "synthetic": True,
             "rules_checked": 6, "total_findings": len(bulgular),
             "severity_counts": sayilar, "findings": bulgular}
    klasor.mkdir(parents=True, exist_ok=True)
    with (klasor / f"{etiket}_rapor.json").open("w", encoding="utf-8") as f:
        json.dump(rapor, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with (klasor / f"{etiket}_bulgular.csv").open("w", encoding="utf-8-sig", newline="") as f:
        yazici = csv.DictWriter(f, fieldnames=[
            "rule_id", "title", "severity", "evidence", "recommendation", "kvkk_risk"])
        yazici.writeheader()
        yazici.writerows(bulgular)
    with (klasor / f"{etiket}_ozet.md").open("w", encoding="utf-8") as f:
        f.write(f"# {veri['senaryo']}\n\nKontrol: 6 | Bulgu: {len(bulgular)}\n\n")
        f.write("| Seviye | Adet |\n|---|---:|\n")
        for seviye, adet in sayilar.items():
            f.write(f"| {seviye} | {adet} |\n")
        f.write("\nSıfır bulgu yalnızca bu altı örnek kuralın geçtiğini gösterir.\n")
    print(f"\n{veri['senaryo']} | 6 kural | {len(bulgular)} bulgu")
    for bulgu in bulgular:
        print(f"  {bulgu['rule_id']} [{bulgu['severity']}] {bulgu['title']}")
    print("  " + " | ".join(f"{s}: {n}" for s, n in sayilar.items()))
    return rapor


def main():
    parser = argparse.ArgumentParser(description="Sentetik JSON güvenlik tarayıcısı")
    parser.add_argument("--config", type=Path, help="Tek bir sentetik JSON dosyası")
    parser.add_argument("--out", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()
    dosyalar = [args.config] if args.config else [
        ROOT / "data/riskli.json", ROOT / "data/guvenli.json"]
    try:
        for dosya in dosyalar:
            veri = yukle(dosya)
            raporla(veri, tara(veri), args.out, dosya.stem)
    except (OSError, ValueError) as hata:
        parser.exit(1, f"HATA: {hata}\n")
    print("\nJSON, CSV ve Markdown raporları kaydedildi.")


if __name__ == "__main__":
    main()
