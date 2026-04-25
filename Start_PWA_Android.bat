@echo off
echo.
echo ===========================================
echo    ABHI PYTHON COMPILER
echo ===========================================
echo.
echo Server Started! Search on phone to open:
echo.
echo PUBLIC ACCESS URL (ngrok):
echo    Ngrok will show the URL below - copy it!
echo.
echo ──────────────────────────────────────────
echo PHONE SEARCH MODE
echo ──────────────────────────────────────────
echo 1. Phone par Chrome ya browser open karo
echo 2. Ngrok ka public URL search karo ya type karo
echo 3. Abhi Python Compiler browser mein khulega
echo 4. Browser mein directly code run karo
echo.
echo ──────────────────────────────────────────

echo TROUBLESHOOTING:
echo ──────────────────────────────────────────
echo • Ngrok URL copy karo aur phone mein paste karo
echo • Agar ngrok block ho jaye to VPN use karo
echo • Same WiFi network par hone ki zaroorat nahi
echo • Chrome browser best results deta hai
echo.
echo ===========================================
echo Starting ngrok tunnel...
echo ===========================================
echo.
cd /d "%~dp0"
start ngrok.exe http 5001
timeout /t 5 /nobreak > nul
python pwa_server.py