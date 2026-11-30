# Clearprice — Teammate Setup Guide

This guide contains everything your teammate or friend needs to set up and run the Clearprice Imaging Scraper on their Windows laptop from this repository.

Repository: **https://github.com/kkartik1729/Scraper_Improve_Center**

---

## 1. Prerequisites on the New Laptop

Before starting, ensure the laptop has:
1. **Windows 10 or 11** (64-bit).
2. **Git** installed ([Download Git for Windows](https://git-scm.com/download/win)).
3. **Python 3.11, 3.12, 3.13, or 3.14 (64-bit)** installed ([Download Python](https://www.python.org/downloads/windows/)).
   > [!IMPORTANT]
   > When installing Python, make sure to check the box: **"Add python.exe to PATH"**.

Check your environment in a PowerShell window:
```powershell
git --version
python --version
python -c "import struct; print(str(struct.calcsize('P') * 8) + '-bit Python')"
```

---

## 2. Clone the Repository

Open PowerShell and choose any folder where you want the project located (e.g. `D:\`, `C:\Projects`, or your user profile):

```powershell
# Example: inside C:\Projects or D:\
git clone https://github.com/kkartik1729/Scraper_Improve_Center.git
cd Scraper_Improve_Center
```

---

## 3. Run One-Click Setup

Inside the repository directory, run:

```powershell
.\setup.bat
```

### What this script automatically does:
1. Creates an isolated virtual environment (`.venv`).
2. Installs all required Python dependencies from `requirements-lock.txt` (pinned compatible versions).
3. Installs headless Chromium browser inside `data\browsers` (isolated from other browsers).
4. Initializes the offline RapidOCR model engine for scanned document and PDF text extraction.
5. Displays `Setup complete`. Press any key to finish.

*(Note: Virtual environment activation is not required; the bat scripts automatically invoke `.venv\Scripts\python.exe` directly).*

---

## 4. Start the Application

Whenever you want to use the scraper, simply run:

```powershell
.\run.bat
```

This starts the local FastAPI server and opens your browser automatically at:
**http://127.0.0.1:8765/**

Keep the terminal window open while using the application. When you are done, press `Ctrl + C` in the terminal to stop the server.

---

## 5. How to Run a Scan with Excel Files

The application has been improved to support batch scanning without restrictive file or row limits:
- **File size**: Up to **50 MB** per `.xlsx` file.
- **Batch upload**: Up to **50 Excel files** at once.
- **Provider rows**: Up to **20,000 providers** per scan.

### Steps:
1. Open http://127.0.0.1:8765/ and navigate to **New scan**.
2. Click **Download Excel template** (or format your existing file).
3. Ensure the Excel sheet follows this format:
   - **Sheet name**: `Providers`
   - **Row 1 Headers**:
     - Column A: `Provider name` (e.g. Center name)
     - Column B: `Official website` (e.g. `https://example-imaging.com`)
     - Column C: `Existing record ID (optional)` (leave blank for new scans)
4. Under **Upload Excel**, click **Choose files** and select your Excel batch file(s).
5. Adjust **Concurrency** (default is 4; can be set to 6 or 8 for faster scans depending on your CPU/network).
6. Click **Start scan**.

---

## 6. Reviewing Results & Exporting

1. Track live scan progress on the **Live scan** page.
2. When the scan finishes, view findings under **Needs review**.
3. Inspect discovered prices, CPT codes, imaging services, addresses, and phone numbers alongside source route evidence.
4. Click **Approve** and **Apply** to save verified data.
5. Export your results anytime using the **Export Excel** button.

---

## 7. Troubleshooting

| Issue | Cause & Solution |
| :--- | :--- |
| `'python' is not recognized` | Python is not in PATH. Re-run Python installer, choose "Modify", and check "Add Python to environment variables". |
| `setup.bat` fails on package installation | Check internet connection. Make sure 64-bit Python 3.11+ is used. |
| Port 8765 already in use | Another instance of Clearprice is running. Either close the previous window or run: `.\.venv\Scripts\python.exe -m clearprice --port 8766` and open `http://127.0.0.1:8766/`. |
| Script execution policy restriction in PowerShell | Not an issue here: `.bat` scripts run standard CMD batch without modifying PowerShell execution policy. |
| Chromium missing error | Run: `$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location).Path 'data\browsers'; .\.venv\Scripts\python.exe -m playwright install chromium` |
