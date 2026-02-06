@echo off
echo ================================================
echo MRA4 Dashboard wird gestartet...
echo ================================================
echo.

REM Python-Installation prüfen
python --version >nul 2>&1
if errorlevel 1 (
    echo FEHLER: Python ist nicht installiert!
    echo Bitte installieren Sie Python 3.8 oder neuer.
    pause
    exit /b 1
)

REM Abhängigkeiten installieren (falls nicht vorhanden)
echo Prüfe Abhängigkeiten...
pip install -r requirements.txt --quiet

REM Anwendung starten
echo.
echo Dashboard startet...
echo Browser öffnet automatisch auf http://127.0.0.1:8050
echo.
echo Zum Beenden: Drücken Sie Strg+C
echo.
python app.py

pause
