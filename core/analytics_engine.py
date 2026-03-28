"""
Oceanic Sentinel - Analytics Engine
Advanced climate metrics and time series analysis
"""

import pandas as pd
import numpy as np
from scipy import stats
from typing import Dict, Tuple, List
import logging

logger = logging.getLogger(__name__)


class AnalyticsEngine:
    """Core analytics for climate intelligence"""
    
    def __init__(self):
        self.cache = {}
        
    def calculate_rate_of_change(self, df: pd.DataFrame, column: str, 
                                 window: int = 12) -> pd.Series:
        """Calculate rolling rate of change"""
        return df[column].diff(window) / window
    
    def calculate_acceleration(self, df: pd.DataFrame, column: str,
                              window: int = 120) -> pd.Series:
        """Calculate second-order derivative (acceleration)"""
        rate = self.calculate_rate_of_change(df, column, window)
        acceleration = rate.diff(window)
        return acceleration
    
    def detect_regime_shifts(self, series: pd.Series, 
                            threshold: float = 2.0) -> List[pd.Timestamp]:
        """Detect significant regime shift points using statistical methods"""
        z_scores = np.abs(stats.zscore(series.dropna()))
        shifts = series[z_scores > threshold].index.tolist()
        return shifts
    
    def calculate_trend_strength(self, series: pd.Series) -> float:
        """Calculate trend strength using R-squared"""
        clean = series.dropna()
        if len(clean) < 2:
            return 0.0
        
        x = np.arange(len(clean))
        y = clean.values
        
        slope, intercept, r_value, _, _ = stats.linregress(x, y)
        return r_value ** 2
    
    def calculate_anomaly_score(self, series: pd.Series, 
                                baseline_years: int = 30) -> pd.Series:
        """Calculate anomaly scores relative to baseline period"""
        baseline = series.iloc[:baseline_years * 12] if len(series) > baseline_years * 12 else series
        mean = baseline.mean()
        std = baseline.std()
        
        return (series - mean) / std if std > 0 else series - mean
    
    def detect_rapid_events(self, series: pd.Series, 
                           percentile: float = 95) -> pd.DataFrame:
        """Detect rapid change events above percentile threshold"""
        rate = series.diff()
        threshold = rate.quantile(percentile / 100)
        
        events = rate[rate > threshold]
        
        return pd.DataFrame({
            'date': events.index,
            'magnitude': events.values,
            'percentile': percentile
        })
    
    def calculate_moving_statistics(self, df: pd.DataFrame, column: str,
                                   windows: List[int] = [12, 60, 120]) -> pd.DataFrame:
        """Calculate multiple moving averages and statistics"""
        result = df[[column]].copy()
        
        for window in windows:
            result[f'ma_{window}'] = df[column].rolling(window=window).mean()
            result[f'std_{window}'] = df[column].rolling(window=window).std()
            
        return result
    
    def calculate_cumulative_change(self, series: pd.Series, 
                                   start_date: pd.Timestamp = None) -> pd.Series:
        """Calculate cumulative change from start date"""
        if start_date:
            series = series[series.index >= start_date]
        
        baseline = series.iloc[0] if len(series) > 0 else 0
        return series - baseline
    
    def generate_summary_statistics(self, df: pd.DataFrame, 
                                   column: str) -> Dict:
        """Generate comprehensive statistical summary"""
        series = df[column].dropna()
        
        return {
            'count': len(series),
            'mean': float(series.mean()),
            'median': float(series.median()),
            'std': float(series.std()),
            'min': float(series.min()),
            'max': float(series.max()),
            'range': float(series.max() - series.min()),
            'skewness': float(stats.skew(series)),
            'kurtosis': float(stats.kurtosis(series)),
            'trend_strength': self.calculate_trend_strength(series),
            'latest_value': float(series.iloc[-1]),
            'change_from_start': float(series.iloc[-1] - series.iloc[0])
        }
