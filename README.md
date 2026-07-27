# XOF (Extendable-Output Function) & SHAKE-256 Kriptografi Simülatörü

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-lightgrey?style=for-the-badge&logo=flask)
![Cryptography](https://img.shields.io/badge/Kriptografi-SHAKE--256-green?style=for-the-badge)

Modern kriptografi eğitiminde Genişletilebilir Çıktı Fonksiyonları (XOF) ve Keccak (SHA-3) tabanlı Sünger (Sponge) mimarisinin çalışma mantığını görselleştirmek ve test etmek amacıyla geliştirilmiş akademik bir simülasyon projesidir.

## 📖 Proje Hakkında
Geleneksel hash algoritmalarının aksine (örn. SHA-256), XOF algoritmaları kullanıcının belirlediği uzunlukta (16, 32, 64, 128 Byte vb.) şifreli çıktılar üretebilmektedir. Bu proje, SHAKE-256 standardını baz alarak; girdi verilerinin nasıl parçalara bölündüğünü (Rate), süngere nasıl emildiğini (**Absorb**) ve istenilen uzunlukta çıktının nasıl elde edildiğini (**Squeeze**) adım adım görselleştirir.

## ✨ Temel Özellikler
- **Matematiksel Doğruluk:** Arka plandaki `xof_core.py` çekirdeği, girdileri FIPS-202 standartlarına uygun 136 Byte'lık (SHAKE-256 Rate) bloklara böler, doldurur (Padding) ve sünger döngüsünü işletir.
- **XOF İspatı:** Sistem üzerinden 16 Byte'tan 128 Byte'a geçiş yapıldığında, başlangıç diziliminin sabit kaldığını, hash değerinin yapısı bozulmadan genişletildiğini kanıtlar.
- **Kapsamlı UTF-8 Desteği:** Asya karakterlerinden (Örn: `暗号化`), karmaşık Emojilere (`🚀✨🛡️`) kadar tüm geniş bytelı karakterleri kusursuz şekilde işler.
- **Siber Terminal Arayüzü:** "Nielsen Kullanılabilirlik İlkeleri" baz alınarak tasarlanan, akıllı tahta ve sunum modlarına (dev ekranlara) %100 uyumlu, kesintisiz ve şık bir terminal arayüzüne sahiptir.

## ⚙️ Kurulum ve Çalıştırma

Projeyi bilgisayarınızda çalıştırmak oldukça basittir. 

### Otomatik Çalıştırma (Windows)
Proje dizinindeki `calistir.bat` dosyasına çift tıklayın. Bu betik:
1. Python'un yüklü olup olmadığını kontrol eder.
2. Gerekli `Flask` kütüphanesi yoksa otomatik olarak kurar.
3. Sunucuyu ayağa kaldırıp projeyi varsayılan tarayıcınızda açar.

### Manuel Çalıştırma
Eğer projeyi manuel olarak başlatmak isterseniz:
```bash
# 1. Gerekli kütüphaneyi kurun
pip install flask

# 2. Uygulamayı başlatın
python app.py
```
Daha sonra tarayıcınızdan `http://127.0.0.1:5001/` adresine giderek arayüze erişebilirsiniz.

## 🏗️ Mimari Yapı

Proje, Esnek Bağlantı (Loose Coupling) prensibine göre tasarlanmıştır:
- `xof_core.py`: Tamamen bağımsız, kendi içinde test edilebilir kriptografik Python modülüdür.
- `app.py`: Çekirdek modülden gelen ham şifre verilerini ve matematiksel analizleri API aracılığıyla istemciye ileten aracı (Flask) katmanıdır.
- `static/` & `templates/`: Tamamen dinamik JavaScript kullanılarak inşa edilmiş, veri değişimlerini sinematik efektlerle terminale basan UI katmanıdır.

## 🧪 Stres ve Dayanıklılık Testleri
Proje, 500+ karakterlik aşırı yoğun metinleri işleyebilir. Test mekanizması sayesinde uzun metinlerin kapasite bloklarını (136 Byte) aştığında algoritmanın kaç adet **Emme (Absorb)** bloğu oluşturduğunu milisaniyeler içinde raporlar. Otomatik birim testleri (Unit Tests) `test_runner.py` aracılığıyla incelenebilir.

## 🎓 Eğitim ve Sunum Modu
Sağ üst köşedeki `❓` butonuna tıklayarak projenin teorik altyapısını ve Sünger Mimarisi tanımlarını okuyabilirsiniz. Sunum esnasında arayüzde yer alan 'Emojiler' ve 'Stress Test' kısayollarını kullanarak sistemin sınırlarını zorlayabilirsiniz.

---
*Bu proje Kriptografi eğitimi ve algoritmaların anlaşılması amacıyla hazırlanmıştır.*
