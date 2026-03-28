# Windows Installation Guide for Oceanic Sentinel

## Quick Fix for Your Error

You're getting a compiler error because pandas is trying to build from source. Here's the fix:

### Option 1: Install Pre-built Packages (RECOMMENDED - 2 minutes)

```powershell
# In your venv, install packages one by one with pre-built wheels
pip install --upgrade pip
pip install numpy
pip install pandas
pip install nicegui
pip install plotly
pip install statsmodels
pip install python-dotenv
pip install openpyxl xlrd
pip install scipy
```

**Skip Prophet for now** - it's optional and causes Windows issues. The platform will work without it!

### Option 2: Use Anaconda (EASIEST - 5 minutes)

```powershell
# Download Anaconda from: https://www.anaconda.com/download
# Then:
conda create -n oceanic python=3.11
conda activate oceanic
conda install -c conda-forge pandas numpy plotly statsmodels openpyxl xlrd scipy python-dotenv
pip install nicegui
# pip install prophet  # Optional
```

### Option 3: Install Visual Studio Build Tools (if you want Prophet)

1. Download: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Install "Desktop development with C++"
3. Restart terminal
4. Try `pip install -r requirements.txt` again

---

## Dataset Location

**Your datasets should be in the `/data/` folder inside the project:**

```
oceanic_sentinel/
├── data/                           ← PUT YOUR FILES HERE
│   ├── sealevel_podaac.csv        ← Sea level data
│   ├── GLB_Ts_dSST.csv            ← Temperature data
│   ├── co2_mm_mlo.csv             ← CO2 data
│   ├── slr-impacts_nov2010.xls    ← Impact scenarios
│   └── WhatsApp_Image...png       ← SpyDX logo
├── core/
├── ui/
├── main.py
└── requirements.txt
```

### Check if files are there:

```powershell
dir data
```

You should see all 5 files listed above.

---

## Complete Windows Setup (Step by Step)

### 1. Extract the ZIP file
Extract `oceanic_sentinel.zip` to `C:\Users\laksh\Downloads\oceanic_sentinel`

### 2. Verify Data Files
```powershell
cd C:\Users\laksh\Downloads\oceanic_sentinel
dir data
```

**You should see:**
- sealevel_podaac.csv (30 KB)
- GLB_Ts_dSST.csv (13 KB)
- co2_mm_mlo.csv (38 KB)
- slr-impacts_nov2010.xls (205 KB)
- WhatsApp_Image...png (12 KB)

### 3. Create Virtual Environment
```powershell
python -m venv venv
venv\Scripts\activate
```

### 4. Install Packages (The Easy Way)
```powershell
pip install --upgrade pip
pip install numpy pandas nicegui plotly statsmodels python-dotenv openpyxl xlrd scipy
```

**Skip prophet** - the ML forecasting will be disabled but everything else works!

### 5. Run the Application
```powershell
python main.py
```

### 6. Open Browser
Go to: http://localhost:8080

---

## Common Windows Issues

### Issue 1: "ModuleNotFoundError: No module named 'core'"
**Fix:** Make sure you're in the `oceanic_sentinel` folder when running:
```powershell
cd oceanic_sentinel
python main.py
```

### Issue 2: "FileNotFoundError: data/sealevel_podaac.csv"
**Fix:** Data files must be in the `data/` subfolder. Check with:
```powershell
dir data
```

### Issue 3: Port 8080 already in use
**Fix:** Edit `.env` file and change port:
```
PORT=8081
```

### Issue 4: Prophet won't install
**Fix:** It's optional! The platform works without it. Just skip ML forecasting features.

---

## Minimal Installation (Works without Prophet)

If you just want to get it running quickly without ML forecasting:

```powershell
pip install nicegui pandas numpy plotly statsmodels python-dotenv openpyxl xlrd scipy
```

Then comment out Prophet imports in `core/ml_forecast.py`:

Change line 13-16 from:
```python
try:
    from prophet import Prophet
    PROPHET_AVAILABLE = True
except ImportError:
```

The platform will automatically disable ML forecasting features but everything else works perfectly!

---

## What Works Without Prophet?

✅ All visualizations
✅ Climate Acceleration Index
✅ Correlation analysis
✅ Scenario simulation
✅ Research assistant
✅ Data export
✅ Live feed simulation
✅ ARIMA forecasting (still works!)

❌ Prophet forecasting only

---

## File Structure Verification

Your folder should look exactly like this:

```
C:\Users\laksh\Downloads\oceanic_sentinel\
│
├── data\                    ← All 5 data files HERE
│   ├── sealevel_podaac.csv
│   ├── GLB_Ts_dSST.csv
│   ├── co2_mm_mlo.csv
│   ├── slr-impacts_nov2010.xls
│   └── WhatsApp_Image_2025-06-07_at_1_29_02_PM-removebg-preview.png
│
├── core\                    ← Python modules
│   ├── __init__.py
│   ├── data_loader.py
│   ├── analytics_engine.py
│   ├── correlation_engine.py
│   ├── derived_metrics.py
│   ├── scenario_simulator.py
│   ├── ml_forecast.py
│   └── research_reasoning_engine.py
│
├── ui\                      ← UI components
│   ├── __init__.py
│   ├── dashboard.py
│   └── research_assistant.py
│
├── assets\
│   └── styles.css
│
├── venv\                    ← Your virtual environment
│
├── main.py                  ← Run this file
├── requirements.txt
├── .env
├── .env.example
├── README.md
├── SETUP_GUIDE.md
└── PROJECT_SUMMARY.md
```

---

## Quick Test

After installation, test if data loads:

```powershell
python -c "from core.data_loader import DataLoader; dl = DataLoader('./data'); print('Data files found:', list(dl.datasets.keys()))"
```

Should output: `Data files found: ['sea_level', 'temperature', 'co2', 'impacts']`

---

## Need Help?

1. Make sure you're in the correct folder: `cd oceanic_sentinel`
2. Check data files exist: `dir data`
3. Verify Python version: `python --version` (should be 3.9+)
4. Check virtual environment is active: You should see `(venv)` in prompt

---

## Success Checklist

- [ ] Extracted oceanic_sentinel.zip
- [ ] Located 5 files in `/data/` folder
- [ ] Created virtual environment
- [ ] Activated virtual environment (see `(venv)` in prompt)
- [ ] Installed packages (numpy, pandas, nicegui, etc.)
- [ ] Ran `python main.py` from oceanic_sentinel folder
- [ ] Opened http://localhost:8080 in browser
- [ ] See the dashboard with NASA-style interface

---

**You're currently at:** Successfully created venv, but failed at package installation

**Next step:** Use Option 1 above to install packages individually

Good luck! 🚀
