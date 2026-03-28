"""
Oceanic Sentinel - Data Loader Module
Handles ingestion and preprocessing of climate datasets
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLoader:
    """Central data ingestion and preprocessing system"""
    
    def __init__(self, data_dir: str = "./data"):
        self.data_dir = Path(data_dir)
        self.datasets = {}
        
    def load_sea_level_data(self, filename: str = "sealevel.podaac.csv") -> pd.DataFrame:
        """Load and preprocess PODAAC sea level data"""
        filepath = self.data_dir / filename
        
        df = pd.read_csv(filepath, skiprows=1, names=['date', 'sea_level'])
        df['date'] = pd.to_datetime(df['date'])
        df['sea_level'] = pd.to_numeric(df['sea_level'], errors='coerce')
        df = df[df['sea_level'] != -999].copy()
        
        df.set_index('date', inplace=True)
        df.sort_index(inplace=True)
        
        logger.info(f"Sea level data loaded: {len(df)} records from {df.index.min()} to {df.index.max()}")
        return df
    
    def load_temperature_data(self, filename: str = "GLB.Ts+dSST.csv") -> pd.DataFrame:
        """Load and preprocess NASA GISS temperature anomaly data"""
        filepath = self.data_dir / filename
        
        df = pd.read_csv(filepath, skiprows=1)
        df = df[df['Year'] >= 1880].copy()
        
        monthly_cols = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                       'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        
        records = []
        for _, row in df.iterrows():
            year = int(row['Year'])
            for month_idx, month in enumerate(monthly_cols, 1):
                if month in row:
                    try:
                        temp = float(row[month])
                        if temp != -999 and not pd.isna(temp):
                            date = pd.Timestamp(year=year, month=month_idx, day=1)
                            records.append({'date': date, 'temperature_anomaly': temp})
                    except (ValueError, TypeError):
                        continue
        
        result = pd.DataFrame(records)
        result.set_index('date', inplace=True)
        result.sort_index(inplace=True)
        
        logger.info(f"Temperature data loaded: {len(result)} records")
        return result
    
    def load_co2_data(self, filename: str = "co2_mm_mlo.csv") -> pd.DataFrame:
        """Load and preprocess Mauna Loa CO2 data"""
        filepath = self.data_dir / filename
        
        df = pd.read_csv(filepath, comment='#', header=None, sep=',',
                        names=['year', 'month', 'decimal_date', 'average', 
                              'interpolated', 'trend', 'days', 'stddev'])
        
        # Convert year and month to numeric, handling any string values
        df['year'] = pd.to_numeric(df['year'], errors='coerce')
        df['month'] = pd.to_numeric(df['month'], errors='coerce')
        
        # Remove rows with invalid year/month
        df = df.dropna(subset=['year', 'month'])
        df['year'] = df['year'].astype(int)
        df['month'] = df['month'].astype(int)
        
        # Filter for years >= 1958
        df = df[df['year'] >= 1958].copy()
        
        # Create date column
        df['date'] = pd.to_datetime(df[['year', 'month']].assign(day=1))
        
        # Convert CO2 values to numeric
        df['co2_ppm'] = pd.to_numeric(df['average'], errors='coerce')
        
        result = df[['date', 'co2_ppm']].copy()
        result.set_index('date', inplace=True)
        result.sort_index(inplace=True)
        
        # Remove invalid values
        result = result[result['co2_ppm'] > 0]
        result = result.dropna()
        
        logger.info(f"CO2 data loaded: {len(result)} records")
        return result
    
    def load_impacts_data(self, filename: str = "slr-impacts_nov2010.xls") -> pd.DataFrame:
        """Load sea level rise impact scenarios"""
        filepath = self.data_dir / filename
        
        try:
            df = pd.read_excel(filepath, engine='xlrd')
            logger.info(f"Impact data loaded: {df.shape}")
            return df
        except Exception as e:
            logger.warning(f"Could not load impacts data: {e}")
            return pd.DataFrame()
    
    def load_all_datasets(self) -> Dict[str, pd.DataFrame]:
        """Load all climate datasets"""
        self.datasets = {}
        
        # Load each dataset with error handling
        try:
            self.datasets['sea_level'] = self.load_sea_level_data()
        except Exception as e:
            logger.error(f"Failed to load sea level data: {e}")
            self.datasets['sea_level'] = pd.DataFrame()
        
        try:
            self.datasets['temperature'] = self.load_temperature_data()
        except Exception as e:
            logger.error(f"Failed to load temperature data: {e}")
            self.datasets['temperature'] = pd.DataFrame()
        
        try:
            self.datasets['co2'] = self.load_co2_data()
        except Exception as e:
            logger.error(f"Failed to load CO2 data: {e}")
            self.datasets['co2'] = pd.DataFrame()
        
        try:
            self.datasets['impacts'] = self.load_impacts_data()
        except Exception as e:
            logger.error(f"Failed to load impacts data: {e}")
            self.datasets['impacts'] = pd.DataFrame()
        
        return self.datasets
    
    def get_data_summary(self) -> Dict:
        """Generate metadata summary for all datasets"""
        summary = {}
        for name, df in self.datasets.items():
            if not df.empty:
                summary[name] = {
                    'records': len(df),
                    'start_date': str(df.index.min()) if hasattr(df, 'index') and len(df.index) > 0 else 'N/A',
                    'end_date': str(df.index.max()) if hasattr(df, 'index') and len(df.index) > 0 else 'N/A',
                    'columns': list(df.columns)
                }
        return summary
