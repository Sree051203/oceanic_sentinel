# Oceanic Sentinel - Quick Setup Guide

## Installation & Launch (5 Minutes)

### Step 1: Install Dependencies

```bash
cd oceanic_sentinel
pip install -r requirements.txt
```

**Note**: Installation takes 2-3 minutes. Prophet may show some warnings during installation - this is normal.

### Step 2: Verify Data Files

Ensure these files exist in `./data/` directory:
- ✓ sealevel_podaac.csv
- ✓ GLB_Ts_dSST.csv
- ✓ co2_mm_mlo.csv
- ✓ slr-impacts_nov2010.xls
- ✓ WhatsApp_Image_2025-06-07_at_1_29_02_PM-removebg-preview.png

### Step 3: Launch Application

```bash
python main.py
```

Application starts on: **http://localhost:8080**

---

## First Time Usage

### 1. Main Dashboard
Upon loading, you'll see:
- **Live Feed Status Bar** (top) - Shows real-time data ingestion status
- **KPI Cards** - Key metrics: Sea Level, Temperature, CO₂, Acceleration Index
- **Time Series Charts** - Interactive Plotly visualizations
- **Climate Acceleration Index (CAI)** - Advanced derivative analysis
- **Correlation Matrix** - Multi-variable relationships
- **Scenario Simulation Panel** - Adjustable projection parameters

### 2. Research Assistant
Click the **science icon** (bottom right) to open the assistant:

**Try these queries:**
- "What is climate acceleration index?"
- "Explain temperature correlation"
- "Why did acceleration increase after 2015?"
- "What are the data sources?"
- "How does the platform work?"

### 3. Data Inspector
Click **"Data Inspector"** expansion panel to view:
- Dataset metadata
- Statistical summaries
- Column information

### 4. Export Data
Click **"Export Data"** button on any chart to save CSV files to `./exports/` directory

---

## Key Features Walkthrough

### Climate Acceleration Index (CAI)
- Located in right column of main dashboard
- Scale: 0-100
- Critical threshold at 75 (red line)
- Click **"Explain CAI"** for detailed methodology

### Scenario Simulation
1. Select emission scenario (Low/Moderate/High/Extreme)
2. Adjust forecast horizon (10-50 years)
3. Click **"Generate Projection"**
4. View risk assessment results

### Machine Learning Forecasts
- Click **"Generate Prophet Forecast"** for Facebook Prophet model
- Click **"Generate ARIMA Forecast"** for ARIMA model
- Click **"Compare Models"** to evaluate performance

### Live Data Feed Simulation
Top bar shows simulated live updates:
- NOAA FEED: ACTIVE
- NASA GISS SYNC: [time] ago
- CO₂ MONITOR: LIVE

Values update every 5 seconds to simulate real-time monitoring.

---

## Troubleshooting

### Port Already in Use
Edit `.env` file and change:
```bash
PORT=8081  # or any available port
```

### Missing Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Data Loading Errors
Verify all files in `./data/` directory are not corrupted:
```bash
ls -lh data/
```

### Prophet Installation Issues (Windows)
```bash
conda install -c conda-forge prophet
```

---

## Configuration Options

Edit `.env` file to customize:

```bash
# Port Configuration
PORT=8080

# Analytics Parameters
FORECAST_YEARS=30          # ML forecast horizon
CONFIDENCE_INTERVAL=0.95   # Statistical confidence
ACCELERATION_WINDOW=10     # Years for acceleration calculation

# Features
ENABLE_LIVE_FEED=true     # Live data simulation
ENABLE_EXPORT=true        # Data export functionality

# UI
THEME=dark                # UI theme
```

---

## Architecture Summary

```
Entry Point: main.py
    ↓
Core Systems:
    • DataLoader - Ingests climate datasets
    • AnalyticsEngine - Time series analysis
    • CorrelationEngine - Multi-variable correlations
    • DerivedMetrics - CAI, CVI calculations
    • ScenarioSimulator - Projections
    • MLForecast - Prophet/ARIMA forecasting
    • ResearchReasoningEngine - Scientific assistant
    ↓
UI Layer:
    • Dashboard - Main console
    • ResearchAssistant - Query interface
```

---

## Production Deployment Notes

### For Local Development
```bash
python main.py
```

### For Production Server
```bash
# With Gunicorn (Linux/Mac)
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8080

# Or with Docker
docker build -t oceanic-sentinel .
docker run -p 8080:8080 oceanic-sentinel
```

### Environment Variables
For production, set these environment variables:
```bash
export APP_NAME="Oceanic Sentinel"
export ENVIRONMENT=production
export AUTO_RELOAD=false
```

---

## Power BI Integration

Export data for Power BI analysis:

1. Click **"Export Data"** on any visualization
2. Files saved to `./exports/` directory
3. In Power BI:
   - Get Data → Text/CSV
   - Select exported file
   - Transform and load

Exported datasets include:
- Sea level time series
- Temperature anomalies
- CO₂ concentrations
- Derived metrics (CAI, CVI)
- Correlation matrices

---

## System Requirements

**Minimum:**
- Python 3.9+
- 4GB RAM
- 500MB disk space
- Modern web browser (Chrome/Firefox/Edge)

**Recommended:**
- Python 3.10+
- 8GB RAM
- 1GB disk space
- Multiple CPU cores for faster ML processing

---

## Next Steps

1. **Explore the Dashboard** - Interact with all visualizations
2. **Query the Assistant** - Test scientific queries
3. **Run Scenarios** - Generate climate projections
4. **Export Data** - Integrate with external tools
5. **Read README.md** - Comprehensive documentation

---

## Support

- **Documentation**: See README.md for detailed information
- **Code Documentation**: Inline docstrings in all modules
- **Research Methodology**: See "Derived Metrics Explanation" section in README.md

---

**Oceanic Sentinel v1.0.0**  
*NASA-Grade Climate Intelligence Platform*

Ready to start? Run: `python main.py`
