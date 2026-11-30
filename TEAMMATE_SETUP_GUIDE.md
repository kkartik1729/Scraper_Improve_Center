# Clearprice — Teammate Setup Guide

This guide contains everything your teammate or friend needs to set up and run the Clearprice Imaging Scraper on their Windows laptop from this repository.

Repository: **https://github.com/kkartik1729/Scraper_Improve_Center**

---

## 1. Prerequisites on the New Laptop

Before starting, ensure the laptop has:
1. **Windows 10 or 11 (64-bit)**.
2. **Git** installed: [https://git-scm.com/download/win](https://git-scm.com/download/win)
3. **Python 3.11, 3.12, 3.13, or 3.14 (64-bit)** installed: [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/)
   > [!IMPORTANT]
   > When installing Python, **be sure to check the box: "Add python.exe to PATH"**.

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

## 3. One-Click Setup

Inside the `Scraper_Improve_Center` folder, run:

```powershell
.\setup.bat
```

### What this script automatically does:
1. Creates an isolated virtual environment (`.venv`).
2. Installs all tested and pinned Python dependencies from `requirements-lock.txt`.
3. Installs headless Chromium browser inside `data\browsers` (isolated from other browsers).
4. Initializes the offline RapidOCR model engine for scanned document and PDF text extraction.
5. Displays `Setup complete`. Press any key to finish.

*(Note: Virtual environment activation is not required; the `.bat` scripts invoke `.venv\Scripts\python.exe` directly).*

---

## 4. Run the Application

Whenever you want to use the scraper, run:

```powershell
.\run.bat
```

This starts the local FastAPI server and opens your web browser at:
👉 **http://127.0.0.1:8765/**

Keep the terminal window running while using the application. When you are done, press `Ctrl + C` in the terminal to stop the server.

> [!TIP]
> If you ever update the code or git pull changes, always stop the server with `Ctrl + C` and run `.\run.bat` again so Python reloads the latest code.

---

## 5. How to Run a Scan with Excel Files

The application has been improved to support batch scanning without restrictive file or row limits:
- **File size**: Up to **50 MB** per `.xlsx` file.
- **Batch upload**: Up to **50 Excel files** at once.
- **Provider capacity**: Up to **20,000 providers** per scan.
- **Shared health system websites**: Fully supported! Multiple distinct centers can now target the same official health system or hospital website without being rejected.

### Steps:
1. Open http://127.0.0.1:8765/ and navigate to **New scan**.
2. Click **Upload Excel**.
3. Choose your batch `.xlsx` file (e.g. `kartik_input_batch_01.xlsx`, `kartik_input_batch_02.xlsx`).
4. Ensure the Excel sheet follows this format:
   - **Sheet name**: `Providers`
   - **Row 1 Headers**:
     - Column A: `Provider name` (e.g. Center name)
     - Column B: `Official website` (e.g. `https://example-imaging.com`)
     - Column C: `Directory record ID (optional)` (leave blank for new scans)
5. Adjust **Concurrency** (default is 4; can be set to 6 or 8 for faster scans).
6. Click **Start scan**.

---

## 6. Reviewing Results & Exporting

1. Track live scan progress on the **Live scan** page.
2. When the scan finishes, view findings under **Needs review**.
3. Inspect discovered self-pay prices, CPT codes, imaging services, addresses, and phone numbers alongside source route evidence.
4. Click **Approve** and **Apply** to save verified data.
5. Export your results anytime using the **Export Excel** button.

---

## 7. Quick Self-Test (Optional)

To verify that your installation and Excel parser are working properly, run:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_scan_excel.py
```
Expected output: `8 passed in ~1s`.

---

## 8. Troubleshooting

| Issue | Cause & Solution |
| :--- | :--- |
| `'python' is not recognized` | Python is not in PATH. Re-run Python installer, choose "Modify", and check "Add Python to environment variables". |
| `setup.bat` fails on package installation | Check internet connection. Make sure 64-bit Python 3.11+ is used. |
| Port 8765 already in use | Another instance of Clearprice is running. Either close the previous window or run: `.\.venv\Scripts\python.exe -m clearprice --port 8766` and open `http://127.0.0.1:8766/`. |
| `duplicate website across selected files` error | You are running an older server session in memory. Press `Ctrl + C` in the server terminal, and re-run `.\run.bat`. |
| Chromium missing error | Run: `$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path (Get-Location).Path 'data\browsers'; .\.venv\Scripts\python.exe -m playwright install chromium` |
