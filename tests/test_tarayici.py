import copy
import json
import tempfile
import unittest
from pathlib import Path

from tarayici import ROOT, yukle, tara, raporla, MIN_PAROLA


class TarayiciTestleri(unittest.TestCase):
    def setUp(self):
        self.riskli = yukle(ROOT / "data/riskli.json")
        self.guvenli = yukle(ROOT / "data/guvenli.json")

    def test_riskli_alti_bulgu(self):
        bulgular = tara(self.riskli)
        self.assertEqual([b["rule_id"] for b in bulgular],
                         ["R01", "R02", "R03", "R04", "R05", "R06"])
        self.assertEqual([b["severity"] for b in bulgular],
                         ["Critical", "High", "High", "Medium", "Critical", "Low"])

    def test_guvenli_sifir_bulgu(self):
        self.assertEqual(tara(self.guvenli), [])

    def test_canli_mfa_degisikligi(self):
        self.riskli["account"]["mfa"] = True
        self.assertEqual(len(tara(self.riskli)), 5)
        self.assertNotIn("R02", [b["rule_id"] for b in tara(self.riskli)])

    def test_parola_esigi(self):
        self.guvenli["password_policy"]["min_length"] = MIN_PAROLA - 1
        self.assertEqual(tara(self.guvenli)[0]["rule_id"], "R04")
        self.guvenli["password_policy"]["min_length"] = MIN_PAROLA
        self.assertEqual(tara(self.guvenli), [])

    def test_risk_baglama_gore(self):
        self.riskli["bucket"]["contains_personal_data"] = False
        self.assertEqual(tara(self.riskli)[0]["severity"], "High")

    def test_gecersiz_ve_eksik_veri(self):
        for degisiklik in ("eksik", "yanlis_tip", "gercek", "bozuk_json"):
            with self.subTest(degisiklik=degisiklik), tempfile.TemporaryDirectory() as tmp:
                veri = copy.deepcopy(self.riskli)
                if degisiklik == "eksik":
                    del veri["account"]["mfa"]
                elif degisiklik == "yanlis_tip":
                    veri["account"]["mfa"] = "false"
                elif degisiklik == "gercek":
                    veri["syntetik"] = False
                p = Path(tmp) / "gecersiz.json"
                p.write_text("{" if degisiklik == "bozuk_json" else json.dumps(veri), encoding="utf-8")
                with self.assertRaises(ValueError):
                    yukle(p)

    def test_rapor_tutarliligi(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            sonuc = raporla(self.riskli, tara(self.riskli), p, "demo")
            kayit = json.loads((p / "demo_rapor.json").read_text(encoding="utf-8"))
            self.assertEqual(sonuc, kayit)
            self.assertEqual(sum(kayit["severity_counts"].values()), kayit["total_findings"])
            self.assertTrue((p / "demo_bulgular.csv").is_file())
            self.assertTrue((p / "demo_ozet.md").is_file())


if __name__ == "__main__":
    unittest.main()
