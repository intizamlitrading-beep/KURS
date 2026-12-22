@echo off
chcp 65001 >nul
cd /d "%~dp0"
py fix_site.py
if errorlevel 1 (
  echo.
  echo Dúzetiw orınlanbadı. Qáte xabarın oqıń.
) else (
  echo.
  echo Endi index.html hám intizamli-logo-fixed.png faylların GitHub repository-niń KURS bas papkasına júkleń.
)
pause
