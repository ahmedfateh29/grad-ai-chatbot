@echo off
cd /d "%~dp0"
start "Qwen backend" cmd /k .venv\Scripts\python.exe backend.py
cd chat-ui
call npm start
