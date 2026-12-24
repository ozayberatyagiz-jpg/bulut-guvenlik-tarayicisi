# Geliştirme ve test notları

Bu kayıt, proje hazırlanırken yapay zekâ desteğiyle gerçekten yürütülen
geliştirme ve test adımlarını özetler. Öğrenci kendi çalıştırma ve düzeltme
deneyimlerini bu dosyaya eklemelidir.

1. Riskli ve düzeltilmiş iki sentetik JSON örneği kullanılarak karşılaştırma yaklaşımı denendi.
2. İlk tasarımda eksik alanın güvenli sayılması ihtimali belirlendi; `yukle` fonksiyonunda zorunlu alan ve kesin tip kontrolü uygulandı.
3. JSON bozuk olduğunda, MFA alanı eksik olduğunda ve boolean yerine metin verildiğinde hata üretildiği otomatik testle doğrulandı.
4. Joker yetki kontrolünün yalnızca tüm listeye eşitliği denetlemesi yetersiz olabileceğinden her öğe içinde `*` aranacak biçimde tasarlandı.
5. MFA değeri false yerine true yapıldığında riskli senaryodaki toplam bulgunun altıdan beşe indiği test edildi.
6. Parola uzunluğu 11 ve 12 değerleriyle sınır koşulu doğrulandı.
7. JSON raporunun toplamının seviye adetleriyle eşleşmesi test edildi; riskli ve düzeltilmiş dosyalara ait sonuçlar sırasıyla 6 ve 0 bulgu verdi.
8. 7 otomatik test başarıyla sonuçlandı; bu sonuçlar gerçek bir bulut ortamının güvenliğini ispatlamaz.
