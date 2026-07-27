# XOF (SHAKE-256) Kriptografi Projesi Sunum Rehberi

Bu rehber, projenizi sunarken izleyebileceğiniz anlaşılır ve nesnel bir akış sunmaktadır.

## 1. Giriş ve Karşılama
Bu aşamada kendi tarzınızla projenin ne olduğundan (Genişletilebilir Çıktı Fonksiyonu / XOF ve SHAKE-256 simülasyonu) kısaca bahsedebilirsiniz. 

## 2. Teorik Altyapı
Uygulamaya geçmeden önce kısaca XOF mimarisinden bahsedebilirsin. Geleneksel Hash fonksiyonları (örneğin SHA-256) her zaman sabit uzunlukta çıktılar üretirken, SHAKE-256 gibi XOF algoritmaları 'Sponge' (Sünger) mimarisini kullanarak bizim belirlediğimiz boyutta (16 Byte, 32 Byte, 128 Byte vb.) şifreli çıktılar verebilirler. Projemizdeki amaç, bu Sünger mimarisinin matematiğini görselleştirerek anlaşılır kılmaktır.

## 3. Canlı Demo ve Uygulamanın Başlatılması
Sunuma başlarken projeyi herkesin makinesinde kolayca test edebilmesi için hazırladığın başlatıcı komut dosyasından (calistir.bat) bahsedebilirsin. Bu .bat dosyası gerekli kütüphaneleri otomatik olarak kuracaktır. Çalıştırdığımızda gerekli sunucu ortamı ayağa kalkıyor ve arayüzümüz açılıyor.

## 4. Temel Çalışma Mantığının Gösterilmesi (Sünger Mimarisi)
*(Metin kutusuna kısa bir kelime, örneğin "Kripto" yazın ve 32 Byte sekmesindeyken GÖNDER'e basın.)*

Şimdi sistemin nasıl çalıştığını açıklayabilirsin. 'Kripto' kelimesini gönderdiğimizde arka plandaki Python çekirdeği şunları yapar:
1. **Emme (Absorb) Aşaması:** Girdi, UTF-8 byte dizisine çevrilir. SHAKE-256'nın kapasite kuralı (Rate) gereği 136 Byte'lık bloklar oluşturulur. Kelimemiz kısa olduğu için 1 bloğa sığar ve eksik kısımlar Padding ile doldurulup süngere 'emilir'.
2. **Sıkma (Squeeze) Aşaması:** İstenilen 32 Byte'lık hedefe ulaşmak için sünger bir kez sıkılır. Normalde her sıkmada 136 byte üretilir ancak sistem, hedeflediğimiz boyutu kırparak bize nihai şifreyi teslim eder.

## 5. UTF-8 ve Stres Testi
*(Sırasıyla 'Emojiler' ve 'Stress Test' kısayol butonlarına basarak çıktıları gösterebilirsin.)*

Kriptografik sistemlerin en büyük sınavının farklı dillerdeki ve formatlardaki verileri hatasız işlemek olduğunu belirtebilirsin. 'Emojiler' testini çalıştırdığımızda; Türkçe karakterlerden emojilere kadar çok çeşitli veri tiplerinin hatasızca byte dizilerine çevrilip aynı standartlarda şifrelendiğini gösterebilirsin.

Aynı şekilde, sisteme uzun bir metin verdiğimizde (Stres Testi), verilerin tek bir bloğa sığmadığını, algoritmanın veriyi matematiksel olarak 4 ayrı 136 Byte'lık 'Absorb' (Emme) bloğuna ayırarak sırayla işlediğini sistem çıktılarında net şekilde gözlemleyebilirsin.

## 6. XOF Özelliğinin İspatı (En Önemli Kısım)
*(Aynı metni önce 16 Byte, sonra 32 Byte, sonra 64 Byte olarak şifreleyerek ekrandaki şifreleri karşılaştırabilirsin.)*

Projeyi diğer standart özet (hash) fonksiyonlarından ayıran en büyük özelliğe geldik. Aynı metni 16 Byte'dan 32 Byte'a çıkardığımızda, oluşan yeni şifrenin ilk 16 karakterinin **asla değişmediğini** gösterebilirsin. Şifre sadece uzamakta (genişletilmekte) ve yapısını korumaktadır. Bu matematiksel ispat, sistemimizin arkasında gerçek bir XOF (Extendable-Output Function) mimarisinin çalıştığının en büyük kanıtıdır.

## 7. Kod İncelemesi ve Kapanış
*(Sağ üstteki '❓' (Yardım) butonuna ve 'KAYNAK KODLAR' sekmesine tıklayabilirsin.)*

Son olarak, sağ üstteki sekmeden teorik kavramların tanımlarına ulaşılabileceğini; Kaynak kodlar sekmesine tıkladığımızda ise sistemin çekirdeğini oluşturan `xof_core.py` modülünün matematiksel implementasyonunu ve arayüzle haberleşmeyi sağlayan `app.py` API katmanını gösterebilirsin. Tüm mimarinin modüler olarak tasarlandığından bahsedebilirsin.
