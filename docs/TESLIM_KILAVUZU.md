# Teslim ve kendi bilgisayarında kontrol

- LMS: 24 Aralık 2026 23.59. Sunum: Cuma, 25 Aralık 2026.
- GitHub: yeni bir **private** repo oluştur ve hocanın doğru GitHub hesabıyla paylaş; istersen kişisel veri içermeyen public repo da olur.
- ZIP'i çıkar, proje klasöründe terminal aç, python tarayici.py ve python -m unittest discover -s tests -v çalıştır.
- Çalışan terminalin tam ekran ekran görüntüsünü al veya 15 saniye ekran kaydı yap. docs/ altına ekle. Komut çıktısı kaydı hazırdır ancak kendi ekran görüntünün yerini tutmaz.
- LMS'ye tarayici.py, data/ altındaki iki JSON girdi (kodla birlikte çalışması için), outputs/ içindeki altı çıktı ve ayrı PDF raporunu yükle. Sistem tek dosya kabul ediyorsa izin verilen biçimi kontrol ederek ZIP kullan; mümkünse hocanın istediği dosyaları ayrı ayrı yükle.
- GitHub çıktıları ve LMS çıktıları aynı olmalı. Canlı denemeleri demo_cikti/ içine kaydet; teslim dosyalarını değiştirme.
- NOTLAR.md dosyasına kendi gerçek test ve öğrenme deneyimlerini ekle. Projeyi canlı sunumda açıklayabileceğinden emin ol.

## Gerçek commit geçmişi
Bugün çalışırken 5 anlamlı commit oluşturulabilir. Ancak bugün 24 Aralık olduğundan, en az iki farklı gün koşulu bu geceki LMS son tarihinden önce artık tek başına sağlanamaz. Tarih uydurma ya da geriye dönük commit yapma. Yarın sunumdan önce gerçek ikinci gün kontrol ve ekran görüntüsü eklenirse GitHub'da iki farklı gün görülebilir; bunun kabul edilip edilmeyeceğini hocaya sor. LMS teslimini geciktirme.

Paketin içindeki bulut_proje.bundle, hazırlık sırasında bugün oluşturulmuş beş gerçek yerel commit içerir (yazar: AI-assisted preparation). Git yüklüyse ZIP ana klasöründe terminal açarak bu geçmişi koruyabilirsin:

```bash
git clone -b main bulut_proje.bundle bulut-tarayici
cd bulut-tarayici
git log --oneline
git remote remove origin
```

Kendi gerçek çalıştırmanı ve notlarını ekleyip kendi Git kimliğinle commit et. Alternatif olarak bundle yerine proje klasörünü kullanırsan aşağıdaki sıra ile sıfırdan kendi geçmişini oluşturabilirsin:
```bash
git init
git add .gitignore requirements.txt data/
git commit -m "Sentetik yapılandırmaları ve proje temelini ekle"
git add tarayici.py
git commit -m "Altı güvenlik kuralını ve raporlamayı ekle"
git add tests/
git commit -m "Otomatik güvenlik kontrol testlerini ekle"
git add outputs/ docs/akis.dot docs/akis_semasi.png docs/canli_calisma_kaydi.txt docs/test_kaydi.txt docs/cikti_onizleme.png
git commit -m "Gerçek tarama çıktılarını ve akış şemasını ekle"
git add README.md NOTLAR.md docs/SUNUM_CALISMA_REHBERI.md docs/TESLIM_KILAVUZU.md
git commit -m "Proje belgelerini ve sunum hazırlığını ekle"
git branch -M main
```
GitHub'da boş repo oluşturduktan sonra, GitHub'ın verdiği gerçek remote URL ile:
```bash
git remote add origin REPO_URL
git push -u origin main
git log --oneline --date=short
```
REPO_URL yer tutucudur. Yarın gerçek bir iyileştirme veya kendi ekran görüntünü ekle ve yeni commit+push yap. Hoca erişimini GitHub Settings > Collaborators üzerinden kontrol et. Bu kılavuz bir teslim rehberidir; GitHub veya LMS'ye otomatik bir gönderim yapılmamıştır.
