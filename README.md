# Bulut Yapılandırma Güvenlik Tarayıcısı

Bulut Bilişim ve Yapay Zekâ — Bireysel proje / Konu 5

## Amaç
Hatalı bulut yapılandırmalarını, gerçek bir sunucuya veya hesaba bağlanmadan,
yerel ve tamamen sentetik JSON dosyaları üzerinde belirlemek; her ihlal için
risk seviyesi, kanıt, çözüm önerisi ve kişisel veri açısından risk ilişkisi üretmek.
Kural tabanlıdır; yapay zekâ modeli veya gerçek ağ taraması içermez.

## Veri kaynağı
İki özgün, sentetik yapılandırma: [riskli.json](data/riskli.json) ve
[guvenli.json](data/guvenli.json). Dış veri kümesi, kimlik bilgisi veya gerçek kişi
verisi yoktur. `contains_personal_data` alanı yalnızca varsayımsal veri sınıfıdır;
dosyalarda kişisel veri bulunmaz. Güvenlik önerileri için aşağıdaki resmî
kaynaklardan yararlanılmıştır; eşikler ve risk seviyeleri bu simülasyonun tasarım kararlarıdır.

## Çalıştırma
Python 3.9 veya üzeri. Harici paket, ücretli hizmet, bağlantı veya API anahtarı yok.
Klasörü terminalde açın:

```bash
python tarayici.py
python -m unittest discover -s tests -v
```

Windows'ta `python` çalışmazsa `py`, macOS'ta gerekirse `python3` kullanın.
İlk komut iki örneği tarar ve `outputs/` altına her senaryo için JSON, CSV, Markdown yazar.
Tek bir örneği taramak veya canlı değişikliği ayrı bir klasöre kaydetmek için:
```bash
python tarayici.py --config data/riskli.json --out demo_cikti
```
Google Colab'da tüm klasörü yükledikten sonra notebook hücresinden
`!python tarayici.py` çalıştırılabilir; ancak yerel terminal yeterlidir.

## Kurallar
| Kod | Kontrol | Örnek seviye | Düzeltme |
|---|---|---|---|
| R01 | Bucket herkese açık | Critical (kişisel veri varsayımı), aksi High | Genel erişimi kapat |
| R02 | MFA devre dışı | High | MFA aç |
| R03 | Disk şifrelenmemiş | High (kişisel veri varsayımı), aksi Medium | Şifreleme uygula |
| R04 | Asgari parola uzunluğu 12'nin altında | Medium | Örnek eşiği uygula |
| R05 | İşlem veya kaynakta joker (*) | Critical | En az ayrıcalık |
| R06 | Olay kaydı devre dışı | Low | Olay kayıtlarını etkinleştir |

12 karakter bu ödevin değiştirilebilir örnek eşiğidir; tek başına parola güvenliğini garanti etmez.
R06'nın Low seçilmesi eğitim senaryosu içindir; gerçek ortamlarda olay kaydı eksikliği çok daha ciddi olabilir.

## Gerçek çalıştırma sonuçları
| Senaryo | Kontrol | Critical | High | Medium | Low | Toplam |
|---|---:|---:|---:|---:|---:|---:|
| Riskli | 6 | 2 | 2 | 1 | 1 | 6 |
| Düzeltilmiş | 6 | 0 | 0 | 0 | 0 | 0 |

Riskli rapor: [JSON](outputs/riskli_rapor.json), [CSV](outputs/riskli_bulgular.csv).
Düzeltilmiş rapor: [JSON](outputs/guvenli_rapor.json), [CSV](outputs/guvenli_bulgular.csv).
[Akış şeması](docs/akis_semasi.png) · [Gerçek komut çıktısı](docs/canli_calisma_kaydi.txt)
· [Test kaydı](docs/test_kaydi.txt).

## KVKK değerlendirmesi
R01 ve R03, kişisel veri içeren kaynak varsayımı altında doğrudan yetkisiz erişim
ve ifşa riski oluşturur. R02, R04 ve R05 hesap ele geçirilmesi veya fazla yetki
üzerinden dolaylı erişim riskini artırabilir. R06 ise olayların fark edilmesi ve
incelenmesini zorlaştırır. KVKK m.12 çerçevesinde uygun teknik ve idari tedbirler
gerekir; bu örnek öneriler kapsamlı uyum denetimi veya hukuki uygunluk kararı değildir.
Gerçek kişi verisi kullanılmamıştır.

## Sınırlılıklar
1. Yalnızca belirlenen JSON şeması ve altı kural desteklenir; gerçek sağlayıcı politikaları işlenmez.
2. Yetki kuralı yalnızca joker karakteri arar; etkili yetkiler, kalıtım, istisnalar ve rol kombinasyonları incelenmez.
3. Parola uzunluğu tek başına yeterli ölçüt değildir; parola tekrarını, kötü parola listelerini ve oturum güvenliğini ölçmez.
4. Risk dereceleri ve KVKK ilişkisi örnek bağlama dayanır; veri miktarı, erişim ortamı ve iş etkisi değerlendirilmez.
5. Sıfır bulgu, gerçek bir sistemin güvenli veya KVKK uyumlu olduğunu kanıtlamaz.

## Resmî başvuru kaynakları
- [KVKK — Veri güvenliğine ilişkin yükümlülükler (m.12)](https://www.kvkk.gov.tr/Icerik/2040/Veri-Guvenligine-Iliskin-Yukumlulukler)
- [KVKK — Kişisel veri güvenliği rehberi](https://kvkk.gov.tr/SharedFolderServer/CMSFiles/7512d0d4-f345-41cb-bc5b-8d5cf125e3a1.pdf)
- [AWS — Depolama güvenliği için iyi uygulamalar](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html)
- [AWS — Erişim denetimi ve en az ayrıcalık](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_protect_data_rest_access_control.html)

Erişim: 24.12.2026. AWS kaynakları kavramsal referanstır; proje hiçbir AWS servisine bağlanmaz.
