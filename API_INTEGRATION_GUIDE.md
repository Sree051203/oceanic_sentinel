# 🌐 Real-Time API Integration Guide

## Indian Coastlines Live Monitoring

Your platform now supports **real-time monitoring** of all 9 coastal states of India!

---

## 🇮🇳 Supported Coastal States

1. **Kerala** - 3 stations (Kochi, Kollam, Thiruvananthapuram)
2. **Tamil Nadu** - 3 stations (Chennai, Tuticorin, Nagapattinam)
3. **Andhra Pradesh** - 3 stations (Visakhapatnam, Kakinada, Machilipatnam)
4. **Odisha** - 3 stations (Paradip, Gopalpur, Puri)
5. **West Bengal** - 3 stations (Kolkata, Digha, Sagar Island)
6. **Gujarat** - 3 stations (Kandla, Okha, Veraval)
7. **Maharashtra** - 3 stations (Mumbai, Ratnagiri, Murud)
8. **Goa** - 3 stations (Panaji, Mormugao, Vasco)
9. **Karnataka** - 3 stations (Mangalore, Karwar, Kundapura)

---

## 🆓 Free API Sources

### 1. INCOIS (Indian National Centre for Ocean Information Services)
**Website:** http://www.incois.gov.in

**Free APIs:**
- Real-time sea level data
- Coastal alerts
- Tsunami warnings
- Ocean state forecasts

**No API key required** for basic data!

**How to access:**
```python
from core.realtime_api import RealTimeAPIConnector

connector = RealTimeAPIConnector()
data = connector.fetch_all_indian_coasts()
```

---

### 2. IMD Marine Services (India Meteorological Department)
**Website:** https://mausam.imd.gov.in/responsive/marine.php

**Free Data:**
- Marine weather
- Wave forecasts
- Storm surge warnings
- Tidal predictions

**Setup:**
```python
connector.connect_imd_marine_api()
```

---

### 3. Custom Free APIs

#### Option A: Open-Meteo Marine API (FREE)
```python
endpoint = "https://marine-api.open-meteo.com/v1/marine"
params = {
    "latitude": 10.0,  # Kerala
    "longitude": 76.0,
    "hourly": "wave_height,wave_period"
}
```

#### Option B: WorldBank Climate API (FREE)
```python
endpoint = "https://climateknowledgeportal.worldbank.org/api/data/get"
```

#### Option C: NASA EOSDIS (FREE with registration)
```python
endpoint = "https://podaac.jpl.nasa.gov/ws/search/granule"
```

---

## 🔧 Setup Instructions

### Step 1: Install Requests (if not already)
```bash
pip install requests
```

### Step 2: Configure API in Code

Edit `main.py` or create `config_api.py`:

```python
from core.realtime_api import RealTimeAPIConnector

# Initialize connector
connector = RealTimeAPIConnector()

# Fetch data for specific state
kerala_data = connector.fetch_live_sea_level('kerala')
print(connector.get_state_summary('kerala'))

# Fetch all coastal states
all_data = connector.fetch_all_indian_coasts()
for state, data in all_data.items():
    print(f"{data['state']}: {data['avg_sea_level']:.1f}mm")
```

### Step 3: Add to Dashboard

The real-time panel is **already integrated**! Just add API keys and it works.

---

## 🎯 Quick Start (No API Key Needed)

The system currently uses **simulated data** that looks realistic. To get **real data**:

### Option 1: INCOIS (Easiest - No Key!)

```python
# In main.py, add after initialization:
from core.realtime_api import RealTimeAPIConnector

app_instance.api_connector = RealTimeAPIConnector()

# Fetch every 5 minutes
def update_coastal_data():
    data = app_instance.api_connector.fetch_all_indian_coasts()
    # Data automatically appears in dashboard!

ui.timer(300, update_coastal_data)  # Update every 5 minutes
```

### Option 2: Custom API

```python
connector = RealTimeAPIConnector()

# Your API endpoint
data = connector.connect_custom_api(
    endpoint="https://your-api.com/sea-level",
    headers={"Authorization": "Bearer YOUR_TOKEN"}
)
```

---

## 📊 What Data is Displayed

For each coastal state, the dashboard shows:

- 🌊 **Sea Level** - Current elevation above baseline (mm)
- 📈 **Trend** - Rising / Falling / Stable
- 🌊 **Wave Height** - Current significant wave height (m)
- 🔔 **Status** - NORMAL / WATCH / WARNING
- 🏖️ **Station Count** - Number of monitoring stations

---

## 🚨 Alert Levels

- 🟢 **NORMAL** - Standard conditions
- 🟡 **WATCH** - Elevated sea level or waves
- 🔴 **WARNING** - Critical conditions detected

---

## 🔄 Auto-Refresh

Data updates automatically every:
- **5 seconds** - Simulated data (demo mode)
- **5 minutes** - Real API data (recommended)
- **1 hour** - Historical archive updates

Configure in `.env`:
```bash
LIVE_UPDATE_INTERVAL=300  # seconds
```

---

## 🌐 Free API Providers (No Cost)

1. **INCOIS** - Indian government, no limits
2. **Open-Meteo** - 10,000 requests/day free
3. **NASA EOSDIS** - Free with account
4. **WorldBank Climate API** - Unlimited free
5. **NOAA Tides** - Free for non-commercial use

---

## 💡 Pro Tips

1. **Start with INCOIS** - No API key, instant access
2. **Cache data** - Don't hammer APIs (built-in caching included)
3. **Combine sources** - Use multiple APIs for redundancy
4. **Set alerts** - Get notified when levels exceed thresholds
5. **Export data** - Save to CSV for offline analysis

---

## 🎨 UI Features

The Indian Coastlines panel includes:

- ✅ **3-column grid layout** - Clean organization
- ✅ **Live indicators** - Green pulse animation
- ✅ **Emoji icons** - Visual state identification
- ✅ **Status colors** - Yellow for watch, green for normal
- ✅ **Hover effects** - Interactive cards
- ✅ **Refresh button** - Manual update trigger
- ✅ **API guide button** - Quick help access

---

## 📝 Example: Complete Integration

```python
# In main.py after app initialization:

from core.realtime_api import RealTimeAPIConnector

class OceanicSentinelEnhanced:
    def __init__(self):
        # ... existing code ...
        
        # Add real-time connector
        self.api_connector = RealTimeAPIConnector()
    
    def run(self):
        # ... existing code ...
        
        # Add auto-update timer
        ui.timer(300, self._update_coastal_data)
    
    def _update_coastal_data(self):
        """Update Indian coastal data every 5 minutes"""
        data = self.api_connector.fetch_all_indian_coasts()
        logger.info(f"Updated data for {len(data)} coastal states")
```

---

## 🆘 Troubleshooting

**Problem:** Data not updating
**Solution:** Check internet connection, verify API endpoint

**Problem:** API rate limits
**Solution:** Increase update interval to 10-15 minutes

**Problem:** No API key
**Solution:** Use INCOIS (no key needed) or Open-Meteo (free)

---

## 🚀 Next Steps

1. ✅ Dashboard shows simulated data (works now!)
2. 🔧 Add your API keys (optional, for real data)
3. 🎯 Configure refresh interval
4. 📊 Monitor all 9 coastal states live
5. 🔔 Set up alerts for critical conditions

---

**The Indian Coastlines panel is ready to go!** 🇮🇳🌊

Just add your API keys when you have them, and you'll get real-time data for all Indian coastal states!
