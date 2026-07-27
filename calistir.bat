@echo off
title XOF Kriptografi Terminali
color 0b

echo ===================================================
echo      XOF KRIPTOGRAFI TERMINALI BASLATILIYOR...
echo ===================================================
echo.

cd /d "%~dp0"

echo [*] Gerekli kutuphaneler kontrol ediliyor (Flask)...
pip install flask >nul 2>&1

echo [*] Sunucu baslatiliyor...
echo.
echo Lutfen tarayicinizda su adrese gidin: http://localhost:5001/
echo (Sunucuyu kapatmak icin bu pencereyi kapatabilirsiniz)
echo ===================================================
echo.

python app.py

pause
