import hashlib
import sys

class XOFGenerator:
    """
    Extendable-Output Function (XOF) Jeneratörü
    SHAKE-256 algoritmasını kullanarak dinamik boyutta hash (özet) üretir.
    """
    
    @staticmethod
    def generate(text: str, byte_length: int) -> str:
        """
        Verilen metni UTF-8 formatında byte'a çevirir ve istenilen boyutta özet çıkarır.
        
        :param text: Şifrelenecek/özeti çıkarılacak metin (Türkçe, Emoji vb. destekler)
        :param byte_length: İstenilen özet boyutu (byte cinsinden)
        :return: Hexadecimal (16'lık) formatta üretilmiş özet string'i
        """
        # 1. Adım: Tüm karakterleri (Türkçe, Emoji vb.) desteklemesi için UTF-8 byte dizisine çeviriyoruz.
        # Bu adım hocanızın Java'daki '.getBytes(StandardCharsets.UTF_8)' mantığı ile birebir aynıdır.
        data_bytes = text.encode('utf-8')
        
        # 2. Adım: SHAKE-256 XOF nesnesini oluşturuyoruz.
        shake = hashlib.shake_256()
        
        # 3. Adım: Veriyi nesneye yüklüyoruz.
        shake.update(data_bytes)
        
        # 4. Adım: İstenilen 'byte_length' boyutunda hex çıktısı üretiyoruz.
        # Not: hexdigest fonksiyonuna verilen parametre 'byte' uzunluğudur.
        # Hex (16'lık) sistemde 1 byte = 2 karakter olduğu için, çıktı uzunluğu her zaman (byte_length * 2) olacaktır.
        result = shake.hexdigest(byte_length)
        
        return result

# Eğer bu dosya doğrudan çalıştırılırsa (Terminal Modu Testi)
if __name__ == '__main__':
    # Windows terminalinde emojilerin hata vermeden yazdırılabilmesi için stdout UTF-8'e zorlanıyor
    sys.stdout.reconfigure(encoding='utf-8')
    
    print("--- XOF (Extendable-Output Function) Terminal Test Modu ---")
    
    test_metni = "Merhaba Kriptografi Dünyası! 🌍 Türkçe karakterler: ĞÜŞİÖÇ ğıüşöç 1234"
    print(f"\nTest Metni: {test_metni}")
    
    # Farklı boyutlarda çıktılar (XOF'in gücü)
    boyutlar = [16, 32, 64] # byte cinsinden
    
    for boyut in boyutlar:
        cikt_hex = XOFGenerator.generate(test_metni, boyut)
        print(f"\n[ {boyut} Byte Çıktı ({len(cikt_hex)} Karakter) ]:")
        print(cikt_hex)
