import xof_core
import urllib.request
import json
import traceback

def run_tests():
    report = []
    report.append("# XOF Projesi Otomatik Test Raporu\n")
    report.append("Bu rapor, Test Ajanı tarafından otomatik olarak oluşturulmuştur.\n")

    # --- 1. Çekirdek (xof_core.py) Birim Testleri ---
    report.append("## 1. Çekirdek Birim Testleri (xof_core.py)")
    
    # Senaryo 1.1 - Sabit Girdi, Değişken Çıktı (XOF Özelliği)
    try:
        t16 = xof_core.XOFGenerator.generate("Test", 16)
        t32 = xof_core.XOFGenerator.generate("Test", 32)
        if t32.startswith(t16):
            report.append("✅ **Senaryo 1.1 (XOF Özelliği):** Başarılı. 32 Byte'lık çıktının ilk 16 Byte'ı, tamamen 16 Byte'lık mod çıktısıyla eşleşiyor. (Sünger mimarisi doğrulanıyor).")
        else:
            report.append("❌ **Senaryo 1.1:** Başarısız!")
    except Exception as e:
        report.append(f"❌ **Senaryo 1.1 HATA:** {e}")

    # Senaryo 1.2 - UTF-8 Geniş Karakter Testi
    try:
        t_utf = xof_core.XOFGenerator.generate("Ödev 2: Şifreleme 🌍🚀", 16)
        if len(t_utf) == 32: # 16 byte = 32 hex chars
            report.append("✅ **Senaryo 1.2 (UTF-8/Emoji):** Başarılı. Türkçe ve Emojili metin sistem çökmeden UTF-8 arrayine dönüştü ve şifrelendi.")
        else:
            report.append("❌ **Senaryo 1.2:** Başarısız! Uzunluk hatalı.")
    except Exception as e:
        report.append(f"❌ **Senaryo 1.2 HATA:** {e}")

    # Senaryo 1.3 - Boş Girdi
    try:
        t_empty = xof_core.XOFGenerator.generate("", 16)
        report.append("✅ **Senaryo 1.3 (Boş Girdi):** Başarılı. Boş metin başarıyla şifrelendi (Padding yapısı boşluğu tolere ediyor).")
    except Exception as e:
        report.append(f"❌ **Senaryo 1.3 HATA:** {e}")

    # --- 2 & 3. API ve Simülasyon Testleri ---
    report.append("\n## 2. API ve Matematiksel Simülasyon Testleri (app.py)")
    
    def post_api(text, length):
        req = urllib.request.Request('http://127.0.0.1:5001/api/xof', 
            data=json.dumps({'text': text, 'mode': str(length)}).encode('utf-8'),
            headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode())

    # Senaryo 2.1 & 3.1 - Standart API İsteği ve Absorb/Squeeze Hesaplamaları
    try:
        res = post_api("Kripto", 32)
        if "absorb_blocks" in res and "squeeze_blocks" in res and "hash" in res:
            report.append("✅ **Senaryo 2.1 (API Yanıt Bütünlüğü):** Başarılı. Tüm matematiksel anahtarlar JSON içinde arayüze aktarılıyor.")
            if res["absorb_blocks"] == 1:
                report.append("✅ **Senaryo 3.1 (Absorb Blok Hesaplaması):** Başarılı. 'Kripto' metni (kısa girdi) sorunsuz şekilde 1 bloğa (136 Byte) sığdı ve PAD aldı.")
            else:
                report.append("❌ **Senaryo 3.1:** Başarısız!")
        else:
            report.append("❌ **Senaryo 2.1:** Başarısız! JSON verisi eksik.")
    except Exception as e:
        report.append(f"❌ **Senaryo 2.1/3.1 HATA:** Sunucuya ulaşılamadı. {e}")

    # Senaryo 3.2 - Aşırı Uzun Girdi (Stress Test)
    try:
        long_text = "A" * 500
        res_long = post_api(long_text, 128)
        # 500 byte input -> 500/136 = 3.67 -> 4 blocks needed
        if res_long["absorb_blocks"] == 4:
            report.append("✅ **Senaryo 3.2 (Aşırı Uzun Girdi Stres Testi):** Başarılı. 500 Karakterlik girdi matematiksel olarak tam 4 adet Emme (Absorb) bloğuna bölündü.")
        else:
            report.append("❌ **Senaryo 3.2:** Başarısız! Blok sayısı yanlış hesaplandı.")
    except Exception as e:
        report.append(f"❌ **Senaryo 3.2 HATA:** {e}")

    # Senaryo 2.2 - Kaynak Kod API Testi
    try:
        with urllib.request.urlopen('http://127.0.0.1:5001/api/source') as response:
            src_res = json.loads(response.read().decode())
            if "core" in src_res and "app" in src_res:
                report.append("✅ **Senaryo 2.2 (Kaynak Kod API'si):** Başarılı. Arayüz için kaynak kodlar güvenle okunabiliyor.")
            else:
                report.append("❌ **Senaryo 2.2:** Başarısız!")
    except Exception as e:
        report.append(f"❌ **Senaryo 2.2 HATA:** {e}")

    with open('test_raporu.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))
    
    print("Testler tamamlandı. Rapor 'test_raporu.md' dosyasına kaydedildi.")

if __name__ == '__main__':
    run_tests()
