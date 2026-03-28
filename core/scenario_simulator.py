"""
Oceanic Sentinel - Scenario Simulator
Dynamic climate scenario modeling and projections
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class ScenarioSimulator:
    """Advanced scenario simulation for climate projections"""
    
    def __init__(self):
        self.scenarios = {}
        
    def generate_projection_dates(self, start_date: pd.Timestamp,
                                  years: int = 30,
                                  freq: str = 'M') -> pd.DatetimeIndex:
        """Generate future date range for projections"""
        periods = years * 12 if freq == 'M' else years
        return pd.date_range(start=start_date, periods=periods, freq=freq)
    
    def simulate_sea_level_scenario(self, historical_df: pd.DataFrame,
                                   scenario: str = 'moderate',
                                   years: int = 30) -> pd.DataFrame:
        """
        Simulate future sea level rise under different scenarios
        Scenarios: low, moderate, high, extreme
        """
        last_date = historical_df.index.max()
        last_value = historical_df['sea_level'].iloc[-1]
        
        # Calculate historical trend
        recent_data = historical_df.tail(120)  # Last 10 years
        x = np.arange(len(recent_data))
        y = recent_data['sea_level'].values
        trend = np.polyfit(x, y, 1)[0]
        
        # Scenario parameters (mm/year acceleration)
        scenario_params = {
            'low': {'base_rate': trend * 12, 'acceleration': 0.1},
            'moderate': {'base_rate': trend * 12 * 1.5, 'acceleration': 0.2},
            'high': {'base_rate': trend * 12 * 2.0, 'acceleration': 0.35},
            'extreme': {'base_rate': trend * 12 * 3.0, 'acceleration': 0.5}
        }
        
        params = scenario_params.get(scenario, scenario_params['moderate'])
        
        # Generate projection
        future_dates = self.generate_projection_dates(last_date, years)
        projections = []
        
        current_value = last_value
        current_rate = params['base_rate'] / 12  # Monthly rate
        
        for i, date in enumerate(future_dates):
            month_fraction = i / 12
            acceleration_factor = 1 + (params['acceleration'] * month_fraction)
            current_value += current_rate * acceleration_factor
            projections.append({
                'date': date,
                'sea_level': current_value,
                'scenario': scenario
            })
        
        result = pd.DataFrame(projections)
        result.set_index('date', inplace=True)
        
        logger.info(f"Generated {scenario} scenario: {len(result)} projection points")
        return result
    
    def simulate_temperature_scenario(self, historical_df: pd.DataFrame,
                                     warming_rate: float = 0.02,
                                     years: int = 30) -> pd.DataFrame:
        """
        Simulate future temperature anomalies
        warming_rate: degrees C per year
        """
        last_date = historical_df.index.max()
        last_value = historical_df['temperature_anomaly'].iloc[-1]
        
        future_dates = self.generate_projection_dates(last_date, years)
        projections = []
        
        # Add natural variability
        np.random.seed(42)
        
        for i, date in enumerate(future_dates):
            months_ahead = i + 1
            trend_increase = (months_ahead / 12) * warming_rate
            natural_var = np.random.normal(0, 0.15)  # Natural variability
            
            projected_value = last_value + trend_increase + natural_var
            projections.append({
                'date': date,
                'temperature_anomaly': projected_value
            })
        
        result = pd.DataFrame(projections)
        result.set_index('date', inplace=True)
        
        return result
    
    def simulate_co2_scenario(self, historical_df: pd.DataFrame,
                            annual_growth_rate: float = 2.5,
                            years: int = 30) -> pd.DataFrame:
        """
        Simulate future CO2 concentrations
        annual_growth_rate: ppm per year
        """
        last_date = historical_df.index.max()
        last_value = historical_df['co2_ppm'].iloc[-1]
        
        future_dates = self.generate_projection_dates(last_date, years)
        projections = []
        
        for i, date in enumerate(future_dates):
            months_ahead = i + 1
            growth = (months_ahead / 12) * annual_growth_rate
            projected_value = last_value + growth
            
            projections.append({
                'date': date,
                'co2_ppm': projected_value
            })
        
        result = pd.DataFrame(projections)
        result.set_index('date', inplace=True)
        
        return result
    
    def calculate_scenario_impacts(self, sea_level_projection: pd.DataFrame,
                                  reference_year: int = 2020) -> Dict:
        """
        Calculate impact metrics for projected scenarios
        """
        # Find values at key years
        impacts = {}
        target_years = [2030, 2040, 2050]
        
        for year in target_years:
            try:
                year_data = sea_level_projection[sea_level_projection.index.year == year]
                if not year_data.empty:
                    value = year_data['sea_level'].mean()
                    
                    # Calculate rise since reference
                    ref_data = sea_level_projection[sea_level_projection.index.year == reference_year]
                    ref_value = ref_data['sea_level'].mean() if not ref_data.empty else value
                    
                    impacts[year] = {
                        'absolute': float(value),
                        'rise_since_ref': float(value - ref_value),
                        'risk_level': self._assess_risk_level(value - ref_value)
                    }
            except Exception as e:
                logger.warning(f"Could not calculate impact for {year}: {e}")
        
        return impacts
    
    def generate_multi_scenario_ensemble(self, historical_df: pd.DataFrame,
                                        years: int = 30) -> pd.DataFrame:
        """
        Generate ensemble of all scenarios for comparison
        """
        scenarios = ['low', 'moderate', 'high', 'extreme']
        ensemble = {}
        
        for scenario in scenarios:
            projection = self.simulate_sea_level_scenario(historical_df, scenario, years)
            ensemble[scenario] = projection['sea_level']
        
        result = pd.DataFrame(ensemble)
        result['ensemble_mean'] = result.mean(axis=1)
        result['ensemble_std'] = result.std(axis=1)
        
        return result
    
    def _assess_risk_level(self, rise_mm: float) -> str:
        """Assess risk level based on sea level rise"""
        if rise_mm < 100:
            return 'LOW'
        elif rise_mm < 300:
            return 'MODERATE'
        elif rise_mm < 600:
            return 'HIGH'
        else:
            return 'CRITICAL'
    
    def calculate_confidence_intervals(self, projections: pd.DataFrame,
                                      confidence: float = 0.95) -> pd.DataFrame:
        """
        Calculate confidence intervals for projections
        """
        result = projections.copy()
        
        # Estimate uncertainty growth over time
        n_years = len(projections) / 12
        uncertainty_growth = np.linspace(0, n_years * 50, len(projections))  # Growing uncertainty
        
        z_score = 1.96 if confidence == 0.95 else 2.576  # 95% or 99%
        
        for col in projections.columns:
            if col != 'scenario':
                result[f'{col}_lower'] = projections[col] - z_score * uncertainty_growth
                result[f'{col}_upper'] = projections[col] + z_score * uncertainty_growth
        
        return result
