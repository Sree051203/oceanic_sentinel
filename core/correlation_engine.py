"""
Oceanic Sentinel - Correlation Engine
Multi-variable climate correlation analysis
"""

import pandas as pd
import numpy as np
from scipy import stats
from typing import Dict, Tuple
import logging

logger = logging.getLogger(__name__)


class CorrelationEngine:
    """Multi-variable correlation and causality analysis"""
    
    def __init__(self):
        self.correlation_cache = {}
        
    def align_timeseries(self, df1: pd.DataFrame, df2: pd.DataFrame,
                        col1: str, col2: str) -> Tuple[pd.Series, pd.Series]:
        """Align two time series to common date range"""
        merged = pd.merge(df1[[col1]], df2[[col2]], 
                         left_index=True, right_index=True, how='inner')
        return merged[col1], merged[col2]
    
    def calculate_correlation(self, series1: pd.Series, series2: pd.Series,
                            method: str = 'pearson') -> Dict:
        """Calculate correlation with statistical significance"""
        clean_data = pd.DataFrame({'x': series1, 'y': series2}).dropna()
        
        if len(clean_data) < 3:
            return {'correlation': 0, 'p_value': 1, 'n': 0}
        
        x = clean_data['x'].values
        y = clean_data['y'].values
        
        if method == 'pearson':
            corr, p_value = stats.pearsonr(x, y)
        elif method == 'spearman':
            corr, p_value = stats.spearmanr(x, y)
        else:
            corr, p_value = stats.kendalltau(x, y)
        
        return {
            'correlation': float(corr),
            'p_value': float(p_value),
            'n': len(clean_data),
            'method': method,
            'significant': p_value < 0.05
        }
    
    def calculate_lagged_correlation(self, series1: pd.Series, series2: pd.Series,
                                    max_lag: int = 24) -> pd.DataFrame:
        """Calculate correlation at different time lags"""
        results = []
        
        for lag in range(-max_lag, max_lag + 1):
            if lag < 0:
                s1 = series1.iloc[:-lag] if -lag < len(series1) else series1
                s2 = series2.iloc[:lag] if -lag < len(series2) else series2
            elif lag > 0:
                s1 = series1.iloc[lag:]
                s2 = series2.iloc[:-lag] if lag < len(series2) else series2
            else:
                s1, s2 = series1, series2
            
            corr_result = self.calculate_correlation(s1, s2)
            results.append({
                'lag': lag,
                'correlation': corr_result['correlation'],
                'p_value': corr_result['p_value']
            })
        
        return pd.DataFrame(results)
    
    def calculate_rolling_correlation(self, series1: pd.Series, series2: pd.Series,
                                     window: int = 120) -> pd.Series:
        """Calculate rolling correlation between two series"""
        aligned_data = pd.DataFrame({'x': series1, 'y': series2}).dropna()
        
        if len(aligned_data) < window:
            return pd.Series(dtype=float)
        
        rolling_corr = aligned_data['x'].rolling(window=window).corr(aligned_data['y'])
        return rolling_corr
    
    def analyze_temperature_sealevel(self, temp_df: pd.DataFrame, 
                                     sl_df: pd.DataFrame) -> Dict:
        """Analyze temperature-sea level relationship"""
        temp_series, sl_series = self.align_timeseries(
            temp_df, sl_df, 'temperature_anomaly', 'sea_level'
        )
        
        correlation = self.calculate_correlation(temp_series, sl_series)
        rolling_corr = self.calculate_rolling_correlation(temp_series, sl_series, 120)
        
        return {
            'overall_correlation': correlation,
            'rolling_correlation': rolling_corr,
            'interpretation': self._interpret_correlation(correlation['correlation'])
        }
    
    def analyze_co2_temperature(self, co2_df: pd.DataFrame,
                               temp_df: pd.DataFrame) -> Dict:
        """Analyze CO2-temperature relationship"""
        co2_series, temp_series = self.align_timeseries(
            co2_df, temp_df, 'co2_ppm', 'temperature_anomaly'
        )
        
        correlation = self.calculate_correlation(co2_series, temp_series)
        lagged = self.calculate_lagged_correlation(co2_series, temp_series, 12)
        
        optimal_lag = lagged.loc[lagged['correlation'].abs().idxmax()]
        
        return {
            'overall_correlation': correlation,
            'lagged_correlations': lagged,
            'optimal_lag': int(optimal_lag['lag']),
            'optimal_correlation': float(optimal_lag['correlation'])
        }
    
    def calculate_multi_variable_correlation(self, datasets: Dict[str, pd.DataFrame]) -> pd.DataFrame:
        """Calculate correlation matrix for multiple variables"""
        data_dict = {}
        
        if 'temperature' in datasets:
            data_dict['temperature'] = datasets['temperature']['temperature_anomaly']
        if 'sea_level' in datasets:
            data_dict['sea_level'] = datasets['sea_level']['sea_level']
        if 'co2' in datasets:
            data_dict['co2'] = datasets['co2']['co2_ppm']
        
        combined = pd.DataFrame(data_dict)
        corr_matrix = combined.corr()
        
        return corr_matrix
    
    def _interpret_correlation(self, corr: float) -> str:
        """Interpret correlation strength"""
        abs_corr = abs(corr)
        direction = "positive" if corr > 0 else "negative"
        
        if abs_corr > 0.9:
            strength = "very strong"
        elif abs_corr > 0.7:
            strength = "strong"
        elif abs_corr > 0.5:
            strength = "moderate"
        elif abs_corr > 0.3:
            strength = "weak"
        else:
            strength = "very weak"
        
        return f"{strength} {direction} correlation"
