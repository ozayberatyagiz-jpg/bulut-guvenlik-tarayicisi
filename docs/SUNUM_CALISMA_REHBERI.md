# Beş dakikalık sunum ve final hazırlığı

## 0:00–1:00 — Canlı demo
"Merhaba, projem bulut yapılandırma güvenlik tarayıcısı. Gerçek hesaba
bağlanmadan iki yapay JSON dosyasını altı kural ile kontrol ediyorum.
Riskli örnekte altı bulgu, düzeltmelerden sonra sıfır bulgu çıkıyor."
Terminalde `python tarayici.py` çalıştır. Bir JSON raporunu aç ve severity,
recommendation, evidence alanlarını göster.

## 1:00–2:00 — Akış ve yorum
Akış şemasını göster: dosya oku, sentetik/alan doğrulaması, altı kural,
bulgu listesi, risk sayımı, üç çıktı biçimi.
"İki kritik bulgu genel erişim ve geniş yetki; doğrudan veri riski
varsayılan kişisel verili bucket ve diskte; diğerleri dolaylı risk."

## 2:00–5:00 — Soru cevap ve canlı değişiklik
Kodun satırlarını anlamadan ezberleme. Aşağıdaki alıştırmaları kendi bilgisayarında yap.

### Canlı deneme (orijinal çıktıları koru)
1. `data/riskli.json` kopyasını `data/demo.json` olarak oluştur.
2. `"mfa": false` değerini `true` yap; önce sonucu tahmin et: 6 → 5, High 2 → 1.
3. `python tarayici.py --config data/demo.json --out demo_cikti` komutunu çalıştır.
4. Sonucu doğrula ve deneme dosyasını sil. Teslim edilen outputs değişmemeli.

### Sorulabilecek sorular
- JSON nedir? Anahtar-değer tabanlı veri biçimi; Python'da sözlük ve listelere çevrilir.
- `json.load(f)` ne yapar? Dosya içeriğini Python nesnesine dönüştürür; `json.dump` tersini yapar.
- `is not True` neden var? Sentetik işaretini kesin boolean True olarak kontrol eder; tek başına gerçek veri olmadığını kanıtlamaz.
- `type(... ) is not tip` neden? Örneğin metin olan "false" geçerli boolean kabul edilmez; bool da int yerine kabul edilmez.
- `not veri["account"]["mfa"]` ne demek? MFA false ise R02 çalışır.
- `any("*" in x for x in ...)` ne yapar? En az bir işlem veya kaynak metninde joker varsa True döner.
- `MIN_PAROLA` değişirse? 12 → 8 yaparsan riskli örnekte R04 kalkar: toplam 5, Medium 0; bu güvenlik önerisi değil sınır testi.
- `contains_personal_data` false olursa ne olur? R01 Critical → High; toplam değişmez.
- `sayilar[bulgu["severity"]] += 1` ne yapar? İlgili seviyenin sayacını artırır.
- `ensure_ascii=False` ne işe yarar? Türkçe karakterleri JSON'da okunur tutar.
- `if __name__ == "__main__"` neden? Dosya doğrudan çalıştırılırsa main çağrılır; test importunda çağrılmaz.
- Sıfır bulgu ne demektir? Altı örnek kontrol geçti; mutlak güvenlik veya hukuki uyum değildir.
- Neden gerçek hesap kullanılmadı? Öğretmen kuralı ve veri güvenliği; tamamen yerel simülasyon.
- MFA ne? Parolaya ek doğrulama faktörü.
- En az ayrıcalık ne? İş için gereken en dar erişim.
- Neden yapay zekâ modeli yok? Konu kural tabanlı Python tarayıcısıdır; ML zorunlu değildir.

## Kendi kendini test et
1. Riskli örnekte iki kritik bulguyu ve sebeplerini açıkla.
2. Bir alanı silince neden hata çıkmasını beklediğini anlat.
3. `logging.enabled=true` yapıldığında hangi seviye ve toplam değişir? Low 0, toplam 5.
4. R03'ün seviyesi hangi koşulda Medium olur?
5. Kodu kapatıp bir sözlük, if koşulu ve append örneğini kağıtta yaz.
