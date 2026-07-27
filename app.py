from flask import Flask, render_template, request, jsonify
import xof_core
import os
import math

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/source', methods=['GET'])
def get_source():
    try:
        # Kodları okuyalım
        with open('xof_core.py', 'r', encoding='utf-8') as f:
            core_code = f.read()
            
        with open('app.py', 'r', encoding='utf-8') as f:
            app_code = f.read()
            
        return jsonify({
            "core": core_code,
            "app": app_code
        })
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/api/xof', methods=['POST'])
def generate_xof():
    data = request.json
    text = data.get('text', '')
    
    # Varsayılan olarak 32 byte uzunluk kullanalım
    mode = data.get('mode', '32')
    
    try:
        length = int(mode)
        
        # Arayüzde aşamaları göstermek için UTF-8 byte dizisini (sayısal) hazırlayalım
        utf8_bytes = list(text.encode('utf-8'))
        input_len = len(utf8_bytes)
        
        # --- KECCAK (SHAKE-256) MATEMATİKSEL SİMÜLASYON ---
        # SHAKE-256 için Rate (Blok) boyutu: 1088 bit = 136 Byte
        rate_bytes = 136
        
        # 1. Absorb (Emme) Aşaması Blok Sayısı
        # Mutlaka padding eklendiği için girdi uzunluğu + 1 (en az) üzerinden hesaplanır
        absorb_blocks = math.ceil((input_len + 1) / rate_bytes)
        if absorb_blocks == 0: absorb_blocks = 1
        
        # Girdi verilerini 136'şar byte'lık bloklara bölelim (Görsellik için)
        absorb_details = []
        for i in range(absorb_blocks):
            start = i * rate_bytes
            end = start + rate_bytes
            block = utf8_bytes[start:end]
            
            # Eğer son bloktaysak eksik kısımlara "PAD" kelimesi ekleyerek doldurduğunu gösterelim
            if len(block) < rate_bytes:
                block.extend(["PAD"] * (rate_bytes - len(block)))
            absorb_details.append(block)
        
        # 2. Squeeze (Sıkma) Aşaması Blok Sayısı
        squeeze_blocks = math.ceil(length / rate_bytes)
        if squeeze_blocks == 0: squeeze_blocks = 1
        
        # Çekirdek fonksiyondan TAM (Kırpılmamış) sıkma sonucunu alalım.
        # Sünger her sıkmada 'rate_bytes' kadar veri verdiği için, tam halini çekiyoruz:
        full_squeeze_bytes = squeeze_blocks * rate_bytes
        full_hex = xof_core.XOFGenerator.generate(text, full_squeeze_bytes)
        
        # Sıkılan veriyi her sıkmada üretilen (136 byte = 272 karakter) bloklara bölelim
        squeeze_details = []
        for i in range(squeeze_blocks):
            start = i * (rate_bytes * 2) # Hex olduğu için 2 ile çarpılır
            end = start + (rate_bytes * 2)
            squeeze_details.append(full_hex[start:end])
            
        # Sonuç olarak kullanıcının istediği uzunluğu kırparak alıyoruz (Hex olduğu için length * 2)
        result_hex = full_hex[:length * 2]
        
        return jsonify({
            "text": text,
            "utf8_bytes": utf8_bytes,
            "rate_bytes": rate_bytes,
            "absorb_blocks": absorb_blocks,
            "absorb_details": absorb_details,
            "squeeze_blocks": squeeze_blocks,
            "squeeze_details": squeeze_details,
            "full_squeeze_bytes": full_squeeze_bytes,
            "length_bytes": length,
            "length_chars": len(result_hex),
            "hash": result_hex
        })
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
