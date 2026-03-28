"""
Oceanic Sentinel - Derived Metrics Module
NASA-grade climate acceleration and composite indices
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple
import logging

logger = logging.getLogger(__name__)


class DerivedMetrics:
    """Calculate advanced climate indices and composite metrics"""
    
    def __init__(self):
        self.metrics_cache = {}
    
    def calculate_climate_acceleration_index(self, df: pd.DataFrame,
                                             column: str = 'sea_level',
                                             window: int = 120) -> pd.DataFrame:
        """
        Calculate Climate Acceleration Index (CAI)
        Second-order rate of change indicating acceleration phases
        """
        result = df[[column]].copy()
        
        # First derivative: velocity
        result['velocity'] = result[column].diff(window) / window
        
        # Second derivative: acceleration
        result['acceleration'] = result['velocity'].diff(window) / window
        
        # Normalize acceleration to create index (0-100 scale)
        acc_clean = result['acceleration'].dropna()
        if len(acc_clean) > 0:
            acc_min = acc_clean.quantile(0.05)
            acc_max = acc_clean.quantile(0.95)
            result['cai'] = ((result['acceleration'] - acc_min) / 
                           (acc_max - acc_min) * 100).clip(0, 100)
        else:
            result['cai'] = 0
        
        # Detect acceleration phases
        result['phase'] = 'stable'
        result.loc[result['acceleration'] > acc_clean.quantile(0.75), 'phase'] = 'accelerating'
        result.loc[result['acceleration'] < acc_clean.quantile(0.25), 'phase'] = 'decelerating'
        
        logger.info("Climate Acceleration Index calculated")
        return result
    
    def calculate_thermal_expansion_coefficient(self, temp_df: pd.DataFrame,
                                               sl_df: pd.DataFrame) -> pd.Series:
        """
        Estimate thermal expansion contribution to sea level rise
        Based on temperature-sea level correlation
        """
        merged = pd.merge(temp_df, sl_df, left_index=True, right_index=True, how='inner')
        
        # Calculate rolling relationship
        window = 120
        merged['temp_change'] = merged['temperature_anomaly'].diff(window)
        merged['sl_change'] = merged['sea_level'].diff(window)
        
        # Estimate coefficient (mm per degree C)
        merged['thermal_coeff'] = merged['sl_change'] / merged['temp_change']
        
        return merged['thermal_coeff'].rolling(window=window).median()
    
    def calculate_coastal_vulnerability_index(self, sl_df: pd.DataFrame,
                                              impacts_df: pd.DataFrame = None) -> pd.Series:
        """
        Calculate Coastal Vulnerability Index (CVI)
        Composite score based on rate of change and acceleration
        """
        cai_result = self.calculate_climate_acceleration_index(sl_df)
        
        # Combine velocity and acceleration with weights
        velocity_norm = (cai_result['velocity'] - cai_result['velocity'].min()) / \
                       (cai_result['velocity'].max() - cai_result['velocity'].min()) * 100
        
        # CVI: 60% acceleration, 40% velocity
        cvi = 0.6 * cai_result['cai'] + 0.4 * velocity_norm
        
        return cvi.fillna(0)
    
    def detect_tipping_points(self, df: pd.DataFrame, column: str,
                             sensitivity: float = 2.5) -> pd.DataFrame:
        """
        Detect potential climate tipping points
        Using curvature analysis and regime shifts
        """
        cai_result = self.calculate_climate_acceleration_index(df, column)
        
        # Calculate rate of acceleration change (jerk)
        cai_result['jerk'] = cai_result['acceleration'].diff(60)
        
        # Identify extreme jerk events (potential tipping points)
        jerk_std = cai_result['jerk'].std()
        threshold = sensitivity * jerk_std
        
        tipping_points = cai_result[abs(cai_result['jerk']) > threshold].copy()
        tipping_points['severity'] = abs(tipping_points['jerk']) / jerk_std
        
        logger.info(f"Detected {len(tipping_points)} potential tipping points")
        return tipping_points[['jerk', 'severity', 'phase']]
    
    def calculate_composite_climate_stress(self, datasets: Dict[str, pd.DataFrame]) -> pd.DataFrame:
        """
        Calculate Composite Climate Stress Index
        Integrates temperature, CO2, and sea level anomalies
        """
        indices = {}
        
        # Temperature stress
        if 'temperature' in datasets:
            temp = datasets['temperature']['temperature_anomaly']
            temp_norm = (temp - temp.mean()) / temp.std()
            indices['temp_stress'] = temp_norm
        
        # CO2 stress
        if 'co2' in datasets:
            co2 = datasets['co2']['co2_ppm']
            co2_baseline = 280  # Pre-industrial
            co2_stress = (co2 - co2_baseline) / co2_baseline * 100
            indices['co2_stress'] = co2_stress
        
        # Sea level stress
        if 'sea_level' in datasets:
            sl = datasets['sea_level']['sea_level']
            sl_norm = (sl - sl.min()) / (sl.max() - sl.min()) * 100
            indices['sl_stress'] = sl_norm
        
        # Combine indices
        combined = pd.DataFrame(indices)
        combined['composite_stress'] = combined.mean(axis=1)
        
        return combined
    
    def calculate_decadal_trends(self, df: pd.DataFrame, column: str) -> pd.DataFrame:
        """
        Calculate decadal trend analysis
        """
        df = df.copy()
        df['decade'] = (df.index.year // 10) * 10
        
        decadal_stats = df.groupby('decade').agg({
            column: ['mean', 'min', 'max', 'std', 'count']
        })
        
        decadal_stats.columns = ['mean', 'min', 'max', 'std', 'count']
        decadal_stats['range'] = decadal_stats['max'] - decadal_stats['min']
        
        return decadal_stats
    
    def calculate_anomaly_persistence(self, series: pd.Series, 
                                     threshold: float = 1.0) -> Dict:
        """
        Calculate how long anomalies persist above threshold
        """
        anomalies = abs(series) > threshold
        
        # Find consecutive sequences
        sequences = []
        current_length = 0
        
        for value in anomalies:
            if value:
                current_length += 1
            else:
                if current_length > 0:
                    sequences.append(current_length)
                current_length = 0
        
        if current_length > 0:
            sequences.append(current_length)
        
        return {
            'avg_persistence': np.mean(sequences) if sequences else 0,
            'max_persistence': max(sequences) if sequences else 0,
            'total_events': len(sequences),
            'pct_anomalous': (anomalies.sum() / len(series)) * 100
        }
