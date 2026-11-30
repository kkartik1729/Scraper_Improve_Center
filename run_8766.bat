@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run setup.bat first.
  pause
  exit /b 1
)
set "PLAYWRIGHT_BROWSERS_PATH=%~dp0data\browsers"
set "CLEARPRICE_DATA_DIR=%~dp0data_8766"

.venv\Scripts\python.exe -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8766/api/session',timeout=2)" >nul 2>&1
if not errorlevel 1 (
  start "" "http://127.0.0.1:8766/#/dashboard"
  exit /b 0
)

start /b "" .venv\Scripts\python.exe -m clearprice --port 8766
powershell -Command "for ($i=0; $i -lt 30; $i++) { try { $r = Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8766/api/session -TimeoutSec 1; if ($r.StatusCode -eq 200) { break } } catch { Start-Sleep -Milliseconds 500 } }"
start "" "http://127.0.0.1:8766/#/dashboard"
echo Clearprice second instance running on http://127.0.0.1:8766
pause
