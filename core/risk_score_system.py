"""
Oceanic Sentinel - Risk Score System
Decision-support scoring model for vulnerability classification
"""

import pandas as pd
import numpy as np
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)


class RiskScoreSystem:
    """Decision-support risk scoring and vulnerability classification"""
    
    def __init__(self):
        # Scoring weights (sum = 1.0)
        self.weights = {
            'sea_level': 0.40,      # 40% weight
            'temp_trend': 0.30,     # 30% weight
            'accel_index': 0.30     # 30% weight
        }
        
        # Risk classification thresholds
        self.risk_levels = {
            'low': (0, 30),
            'moderate': (30, 60),
            'high': (60, 100)
        }
        
    def calculate_risk_score(self, sea_level_value: float,
                            temp_trend_value: float,
                            accel_index_value: float,
                            normalize: bool = True) -> Dict:
        """
        Calculate comprehensive risk score
        
        Risk Score = weighted(sea_level + temp_trend + accel_index)
        
        Args:
            sea_level_value: Current sea level rise (mm)
            temp_trend_value: Temperature anomaly trend (°C)
            accel_index_value: Climate Acceleration Index (0-100)
            normalize: Whether to normalize inputs to 0-100 scale
        
        Returns:
            Dictionary with risk score and classification
        """
        # Normalize inputs if requested
        if normalize:
            sea_level_norm = self._normalize_sea_level(sea_level_value)
            temp_trend_norm = self._normalize_temperature(temp_trend_value)
            accel_norm = accel_index_value  # Already 0-100
        else:
            sea_level_norm = sea_level_value
            temp_trend_norm = temp_trend_value
            accel_norm = accel_index_value
        
        # Calculate weighted score
        risk_score = (
            self.weights['sea_level'] * sea_level_norm +
            self.weights['temp_trend'] * temp_trend_norm +
            self.weights['accel_index'] * accel_norm
        )
        
        # Ensure score is within 0-100
        risk_score = np.clip(risk_score, 0, 100)
        
        # Classify risk level
        risk_level = self._classify_risk(risk_score)
        
        # Generate assessment
        result = {
            'risk_score': float(risk_score),
            'risk_level': risk_level,
            'risk_category': self._get_risk_category_name(risk_level),
            'components': {
                'sea_level': {
                    'value': sea_level_value,
                    'normalized': sea_level_norm,
                    'contribution': self.weights['sea_level'] * sea_level_norm
                },
                'temperature_trend': {
                    'value': temp_trend_value,
                    'normalized': temp_trend_norm,
                    'contribution': self.weights['temp_trend'] * temp_trend_norm
                },
                'acceleration_index': {
                    'value': accel_index_value,
                    'normalized': accel_norm,
                    'contribution': self.weights['accel_index'] * accel_norm
                }
            },
            'interpretation': self._generate_interpretation(risk_score, risk_level),
            'recommendations': self._generate_recommendations(risk_level)
        }
        
        logger.info(f"Risk score calculated: {risk_score:.1f} ({risk_level})")
        
        return result
    
    def calculate_regional_risk_scores(self, regions_data: List[Dict]) -> List[Dict]:
        """
        Calculate risk scores for multiple regions
        
        Args:
            regions_data: List of dicts with sea_level, temp_trend, accel_index per region
        
        Returns:
            List of risk assessments per region
        """
        results = []
        
        for region in regions_data:
            score = self.calculate_risk_score(
                sea_level_value=region['sea_level'],
                temp_trend_value=region['temp_trend'],
                accel_index_value=region['accel_index']
            )
            score['region_name'] = region.get('name', 'Unknown')
            results.append(score)
        
        # Sort by risk score
        results.sort(key=lambda x: x['risk_score'], reverse=True)
        
        return results
    
    def _normalize_sea_level(self, value: float) -> float:
        """Normalize sea level to 0-100 scale"""
        # Assume 0mm = score 0, 300mm = score 100
        return np.clip((value / 300) * 100, 0, 100)
    
    def _normalize_temperature(self, value: float) -> float:
        """Normalize temperature anomaly to 0-100 scale"""
        # Assume 0°C = score 0, 2.0°C = score 100
        return np.clip((value / 2.0) * 100, 0, 100)
    
    def _classify_risk(self, score: float) -> str:
        """Classify risk score into level"""
        if score < self.risk_levels['low'][1]:
            return 'low'
        elif score < self.risk_levels['moderate'][1]:
            return 'moderate'
        else:
            return 'high'
    
    def _get_risk_category_name(self, level: str) -> str:
        """Get display name for risk category"""
        names = {
            'low': 'Low Risk',
            'moderate': 'Moderate Risk',
            'high': 'High Risk'
        }
        return names.get(level, 'Unknown')
    
    def _generate_interpretation(self, score: float, level: str) -> str:
        """Generate human-readable interpretation"""
        interpretations = {
            'low': f'Risk score of {score:.1f} indicates low vulnerability. Current trends are within acceptable parameters for standard adaptation planning.',
            'moderate': f'Risk score of {score:.1f} indicates moderate vulnerability. Enhanced monitoring and proactive adaptation measures are recommended.',
            'high': f'Risk score of {score:.1f} indicates high vulnerability. Immediate action required to strengthen coastal resilience and implement comprehensive adaptation strategies.'
        }
        return interpretations.get(level, 'Risk assessment inconclusive.')
    
    def _generate_recommendations(self, level: str) -> List[str]:
        """Generate actionable recommendations based on risk level"""
        recommendations = {
            'low': [
                'Continue routine monitoring and data collection',
                'Maintain existing coastal protection infrastructure',
                'Conduct periodic vulnerability assessments',
                'Update long-term adaptation strategies as needed'
            ],
            'moderate': [
                'Increase monitoring frequency and spatial coverage',
                'Initiate enhanced stakeholder engagement programs',
                'Accelerate infrastructure hardening for critical assets',
                'Develop detailed regional adaptation action plans',
                'Establish early warning system protocols'
            ],
            'high': [
                'Implement emergency response protocols immediately',
                'Prioritize protection of critical infrastructure',
                'Accelerate nature-based coastal protection solutions',
                'Initiate managed retreat planning for high-risk zones',
                'Establish dedicated climate adaptation funding mechanisms',
                'Coordinate with regional and national emergency management',
                'Conduct comprehensive community preparedness training'
            ]
        }
        return recommendations.get(level, ['Conduct comprehensive risk assessment'])
    
    def generate_risk_dashboard_data(self, current_data: Dict) -> Dict:
        """
        Generate formatted data for dashboard risk score panel
        
        Args:
            current_data: Dict with sea_level, temp_trend, accel_index
        
        Returns:
            Dashboard-ready data structure
        """
        risk_assessment = self.calculate_risk_score(
            sea_level_value=current_data['sea_level'],
            temp_trend_value=current_data['temp_trend'],
            accel_index_value=current_data['accel_index']
        )
        
        # Add visualization data
        risk_assessment['gauge_data'] = {
            'score': risk_assessment['risk_score'],
            'sectors': [
                {'range': [0, 30], 'color': '#10B981', 'label': 'Low'},
                {'range': [30, 60], 'color': '#F59E0B', 'label': 'Moderate'},
                {'range': [60, 100], 'color': '#EF4444', 'label': 'High'}
            ]
        }
        
        # Add component breakdown for stacked bar
        risk_assessment['component_breakdown'] = [
            {
                'name': 'Sea Level',
                'value': risk_assessment['components']['sea_level']['contribution'],
                'percentage': self.weights['sea_level'] * 100
            },
            {
                'name': 'Temperature',
                'value': risk_assessment['components']['temperature_trend']['contribution'],
                'percentage': self.weights['temp_trend'] * 100
            },
            {
                'name': 'Acceleration',
                'value': risk_assessment['components']['acceleration_index']['contribution'],
                'percentage': self.weights['accel_index'] * 100
            }
        ]
        
        return risk_assessment
    
    def get_historical_risk_trend(self, time_series_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate risk score trend over time
        
        Args:
            time_series_data: DataFrame with columns: sea_level, temp_trend, accel_index
        
        Returns:
            DataFrame with risk_score column added
        """
        risk_scores = []
        
        for idx, row in time_series_data.iterrows():
            score = self.calculate_risk_score(
                sea_level_value=row['sea_level'],
                temp_trend_value=row['temp_trend'],
                accel_index_value=row['accel_index']
            )
            risk_scores.append(score['risk_score'])
        
        result = time_series_data.copy()
        result['risk_score'] = risk_scores
        result['risk_level'] = result['risk_score'].apply(self._classify_risk)
        
        return result
