@echo off
echo Starting Abhi Python Compiler Web App...
echo Open http://localhost:5000 in your browser
echo Or access from phone: Find your IP address and use http://YOUR_IP:5000
cd /d "%~dp0"
python abhi_compiler.py
pause