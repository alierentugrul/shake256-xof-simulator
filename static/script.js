document.addEventListener('DOMContentLoaded', () => {
    const terminal = document.getElementById('term-main');
    const inputField = document.getElementById('cli-input');
    const tabBtns = document.querySelectorAll('.tab-btn:not(#help-btn)');
    const clearBtn = document.getElementById('clear-btn');

    let currentLength = '32'; // varsayılan

    function delay(ms) { return new Promise(res => setTimeout(res, ms)); }

    clearBtn.addEventListener('click', () => {
        terminal.innerHTML = '';
        inputField.value = ''; // Metin kutusunu da temizle
        printLine('[SİSTEM] Terminal belleği temizlendi.', 'system-msg'); // Nielsen İlke 1
        inputField.focus();
    });
    
    // Nielsen İlke 2: Yardım Modalı
    const helpBtn = document.getElementById('help-btn');
    const helpModal = document.getElementById('help-modal');
    const closeModal = document.getElementById('close-modal');
    
    if (helpBtn) {
        helpBtn.addEventListener('click', () => helpModal.style.display = 'flex');
        closeModal.addEventListener('click', () => helpModal.style.display = 'none');
        window.addEventListener('click', (e) => {
            if (e.target === helpModal) helpModal.style.display = 'none';
        });
    }

    // Nielsen İlke 6: Terminal Geçmişi (History)
    const cmdHistory = [];
    let historyIndex = -1;
    
    inputField.addEventListener('keydown', (e) => {
        if (e.key === 'ArrowUp') {
            e.preventDefault();
            if (historyIndex > 0) {
                historyIndex--;
                inputField.value = cmdHistory[historyIndex];
            }
        } else if (e.key === 'ArrowDown') {
            e.preventDefault();
            if (historyIndex < cmdHistory.length - 1) {
                historyIndex++;
                inputField.value = cmdHistory[historyIndex];
            } else {
                historyIndex = cmdHistory.length;
                inputField.value = '';
            }
        }
    });

    let sourceLoaded = false;
    
    tabBtns.forEach(btn => {
        btn.addEventListener('click', async () => {
            const mode = btn.getAttribute('data-mode');
            
            tabBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            
            if (mode === 'kaynak') {
                document.querySelector('.app-container').classList.add('expanded');
                document.getElementById('term-main').style.display = 'none';
                document.getElementById('input-area').style.display = 'none';
                document.getElementById('shortcut-bar').style.display = 'none';
                document.getElementById('term-kaynak').style.display = 'flex';
                
                if (!sourceLoaded) {
                    try {
                        const res = await fetch('/api/source');
                        const data = await res.json();
                        if (data.error) throw new Error(data.error);
                        
                        const leftTerm = document.getElementById('term-kaynak-left');
                        const rightTerm = document.getElementById('term-kaynak-right');
                        
                        const codeLeft = document.createElement('pre');
                        codeLeft.innerHTML = `<code class="language-python">${Prism.highlight(data.core, Prism.languages.python, 'python')}</code>`;
                        leftTerm.appendChild(codeLeft);
                        
                        const codeRight = document.createElement('pre');
                        codeRight.innerHTML = `<code class="language-python">${Prism.highlight(data.app, Prism.languages.python, 'python')}</code>`;
                        rightTerm.appendChild(codeRight);
                        
                        sourceLoaded = true;
                    } catch (err) {
                        console.error("Kaynak kodlar yüklenemedi", err);
                    }
                }
            } else {
                document.querySelector('.app-container').classList.remove('expanded');
                document.getElementById('term-kaynak').style.display = 'none';
                document.getElementById('term-main').style.display = 'block';
                document.getElementById('shortcut-bar').style.display = 'flex';
                document.getElementById('input-area').style.display = 'flex';
                
                currentLength = mode;
                printLine(`[SİSTEM] XOF Boyutu değiştirildi: ${currentLength} Byte.`, 'system-msg');
                inputField.focus();
            }
        });
    });

    // Yardımcı Animasyon ve Format Fonksiyonları

    function formatHexDump(hexStr) {
        let output = "";
        for (let i = 0; i < hexStr.length; i += 32) {
            const offset = (i / 2).toString(16).padStart(8, '0');
            const chunk = hexStr.substr(i, 32);
            let hexRow = "";
            for (let j = 0; j < chunk.length; j += 2) {
                hexRow += chunk.substr(j, 2) + " ";
            }
            output += `${offset}  ${hexRow}\n`;
        }
        return output.trim();
    }

    function printLine(text, className = "output-line", isHTML = false) {
        const div = document.createElement('div');
        div.className = className.includes("output-line") ? className : `output-line ${className}`;
        if (isHTML) {
            div.innerHTML = text;
        } else {
            div.textContent = text;
        }
        terminal.appendChild(div);
        terminal.scrollTo({ top: terminal.scrollHeight, behavior: 'smooth' });
    }

    const shortcutBtns = document.querySelectorAll('.shortcut-btn');
    shortcutBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const text = btn.getAttribute('data-text');
            inputField.value = text;
            inputField.focus();
        });
    });

    async function submitQuery() {
        const text = inputField.value.trim();
        if (!text) return;
        
        // Geçmişe ekle (Nielsen)
        if (cmdHistory[cmdHistory.length - 1] !== text) {
            cmdHistory.push(text);
        }
        historyIndex = cmdHistory.length;
        
        inputField.value = '';
        inputField.disabled = true; // Spam'i önle
        
        printLine(`--------------------------------------------------`, 'system-msg');
        printLine(`[SİSTEM] Hedef Metin:\n"${text}"`, 'system-msg');
        printLine(`=> (${currentLength} Byte modunda) şifreleme işlemi başlatıldı...`, 'system-msg');
        
        // Progress Bar Animasyonu
        const progressLine = document.createElement('div');
        progressLine.className = 'output-line system-msg';
        terminal.appendChild(progressLine);

        let progress = 0;
        const progressInterval = setInterval(() => {
            progress += 20;
            const filled = Math.floor(progress / 10);
            const empty = 10 - filled;
            progressLine.textContent = `[${'█'.repeat(filled)}${'░'.repeat(empty)}] %${progress}`;
        }, 80);

        await delay(500); // Animasyonun görünmesi için bekle
        clearInterval(progressInterval);
        progressLine.textContent = `[██████████] %100 Başarılı`;
        await delay(200);
        
        try {
            const res = await fetch('/api/xof', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text, mode: currentLength })
            });
            
            const data = await res.json();
            
            if (data.error) {
                printLine(`[HATA] ${data.error}`, 'error-msg');
                inputField.disabled = false;
                inputField.focus();
                return;
            }
            
            printLine("--- ŞİFRELEME AŞAMALARI ---", "header-msg");
            await delay(200);
            printLine(`[ADIM 1] UTF-8 Byte Karşılıkları: [${data.utf8_bytes.join(', ')}]`, "output-line");
            
            await delay(400);
            printLine(`\n[ADIM 2] SHAKE-256 Süngeri (Sponge) 'Emme' (Absorb) Aşaması:`, "system-msg");
            await delay(200);
            printLine(` - Sünger kapasitesi (Rate) gereği veriler ${data.rate_bytes} Byte'lık bloklara bölündü.`, "output-line");
            printLine(` - Padding (Doldurma) eklendi ve toplam ${data.absorb_blocks} Blok (Rate) halinde süngere emildi:`, "output-line");
            for (let i = 0; i < data.absorb_details.length; i++) {
                await delay(150);
                printLine(`    => <span style="color: #ffbd2e; font-weight: bold; text-shadow: 0 0 5px rgba(255,189,46,0.5);">Blok ${i + 1} [136 Byte]:</span> [${data.absorb_details[i].join(', ')}]`, "output-line", true);
            }
            
            await delay(500);
            printLine(`\n[ADIM 3] SHAKE-256 Süngeri 'Sıkma' (Squeeze) Aşaması:`, "system-msg");
            await delay(200);
            printLine(` - İstenilen Hedef Boyut: ${data.length_bytes} Byte`, "output-line");
            printLine(` - Sünger her sıkıldığında tam ${data.rate_bytes} Byte veri kusar.`, "output-line");
            printLine(` - Hedefe ulaşmak için sünger ${data.squeeze_blocks} kez sıkıldı (Toplam ${data.full_squeeze_bytes} Byte üretildi):`, "output-line");
            for (let i = 0; i < data.squeeze_details.length; i++) {
                await delay(150);
                printLine(`    => <span style="color: #ffbd2e; font-weight: bold; text-shadow: 0 0 5px rgba(255,189,46,0.5);">Sıkma ${i + 1} Çıktısı [136 Byte]:</span> <span style="color: #27c93f;">${data.squeeze_details[i]}</span>`, "output-line", true);
            }
            await delay(200);
            printLine(` - Üretilen ${data.full_squeeze_bytes} Byte verinin sadece ilk ${data.length_bytes} Byte'lık kısmı ayrıştırıldı, kalanlar süngerde bırakıldı.`, "output-line");
            
            await delay(600);
            printLine("\n--- NİHAİ ÜRETİLEN ÖZET (XOF ÇIKTISI & HEX DUMP) ---", "header-msg");
            printLine(`Girdi: ${data.text}`, "output-line");
            printLine(`Nihai Boyut: ${data.length_bytes} Byte / ${data.length_chars} Karakter`, "system-msg");
            await delay(300);
            printLine(formatHexDump(data.hash), "hash-msg");
            
            await delay(300);
            printLine("------------------------------------------------------------", "system-msg");
            printLine("", "output-line"); // boşluk

        } catch (err) {
            printLine("Sunucuya bağlanılamadı.", "error-msg");
        }
        
        inputField.disabled = false;
        inputField.focus();
    }

    inputField.addEventListener('keypress', async (e) => {
        if (e.key === 'Enter') {
            await submitQuery();
        }
    });

    const sendBtn = document.getElementById('send-btn');
    if (sendBtn) {
        sendBtn.addEventListener('click', async () => {
            await submitQuery();
        });
    }
});
