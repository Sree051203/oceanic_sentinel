"""
Oceanic Sentinel - Research Reasoning Engine
Scientific analysis and hypothesis generation system
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
import logging

logger = logging.getLogger(__name__)


class ResearchReasoningEngine:
    """Scientific reasoning and hypothesis generation"""
    
    def __init__(self):
        self.knowledge_base = self._initialize_knowledge_base()
        self.analysis_cache = {}
    
    def _initialize_knowledge_base(self) -> Dict:
        """Initialize scientific knowledge base"""
        return {
            'sea_level_drivers': [
                'Thermal expansion of ocean water',
                'Glacier and ice sheet melting',
                'Groundwater extraction',
                'Land water storage changes',
                'Ocean circulation patterns'
            ],
            'temperature_factors': [
                'Greenhouse gas concentrations',
                'Solar irradiance variations',
                'Volcanic aerosols',
                'El Niño Southern Oscillation',
                'Arctic Oscillation'
            ],
            'acceleration_thresholds': {
                'low': 0.1,
                'moderate': 0.2,
                'high': 0.35,
                'critical': 0.5
            }
        }
    
    def analyze_acceleration_event(self, date: pd.Timestamp, 
                                   acceleration_value: float,
                                   context_data: Dict) -> Dict:
        """
        Analyze acceleration event and generate hypothesis
        """
        observation = self._generate_observation(date, acceleration_value, context_data)
        hypothesis = self._generate_hypothesis(acceleration_value, context_data)
        confidence = self._calculate_confidence(context_data)
        sources = self._identify_data_sources(context_data)
        
        return {
            'observation': observation,
            'hypothesis': hypothesis,
            'confidence_level': confidence,
            'data_sources': sources,
            'timestamp': date,
            'acceleration_value': acceleration_value
        }
    
    def explain_correlation(self, variable1: str, variable2: str,
                          correlation: float, p_value: float,
                          time_range: Tuple[pd.Timestamp, pd.Timestamp]) -> Dict:
        """
        Explain correlation between climate variables
        """
        observation = f"Analysis of {variable1} and {variable2} relationship from {time_range[0].year} to {time_range[1].year} reveals correlation coefficient of {correlation:.3f} (p={p_value:.4f})."
        
        # Determine significance
        significance = "statistically significant" if p_value < 0.05 else "not statistically significant"
        strength = self._interpret_correlation_strength(abs(correlation))
        
        # Generate hypothesis based on variables
        hypothesis = self._generate_correlation_hypothesis(variable1, variable2, correlation)
        
        # Confidence assessment
        confidence = self._assess_correlation_confidence(correlation, p_value)
        
        return {
            'observation': observation,
            'hypothesis': hypothesis,
            'confidence_level': confidence,
            'significance': significance,
            'strength': strength,
            'data_sources': f"{variable1} dataset, {variable2} dataset"
        }
    
    def explain_climate_index(self, index_name: str, 
                            current_value: float,
                            historical_context: Dict) -> Dict:
        """
        Explain climate index meaning and implications
        """
        explanations = {
            'climate_acceleration_index': {
                'definition': 'Second-order rate of change in sea level rise, measuring acceleration phases.',
                'interpretation': self._interpret_cai_value(current_value),
                'implications': self._assess_cai_implications(current_value)
            },
            'coastal_vulnerability_index': {
                'definition': 'Composite metric combining sea level velocity and acceleration.',
                'interpretation': self._interpret_cvi_value(current_value),
                'implications': 'Indicates relative risk level for coastal infrastructure and ecosystems.'
            },
            'thermal_expansion_coefficient': {
                'definition': 'Rate of sea level change per degree of temperature increase.',
                'interpretation': 'Quantifies temperature-driven ocean volume expansion.',
                'implications': 'Critical for attribution studies and future projections.'
            }
        }
        
        info = explanations.get(index_name, {
            'definition': 'Climate metric derived from observational data.',
            'interpretation': f'Current value: {current_value:.2f}',
            'implications': 'Requires further contextual analysis.'
        })
        
        return {
            'observation': f"Current {index_name}: {current_value:.2f}",
            'hypothesis': info['definition'],
            'interpretation': info['interpretation'],
            'implications': info['implications'],
            'confidence_level': 'HIGH',
            'data_sources': 'Derived from integrated climate datasets'
        }
    
    def analyze_trend_shift(self, series: pd.Series,
                          shift_date: pd.Timestamp,
                          before_trend: float,
                          after_trend: float) -> Dict:
        """
        Analyze regime shift or trend change
        """
        change_pct = ((after_trend - before_trend) / abs(before_trend)) * 100
        
        observation = f"Trend shift detected at {shift_date.year}. Rate changed from {before_trend:.4f} to {after_trend:.4f} ({change_pct:+.1f}%)."
        
        # Identify potential causes
        potential_causes = self._identify_shift_causes(shift_date)
        
        hypothesis = f"Regime shift likely driven by: {', '.join(potential_causes)}. Requires cross-validation with auxiliary climate indicators."
        
        confidence = 'MODERATE' if abs(change_pct) > 20 else 'LOW'
        
        return {
            'observation': observation,
            'hypothesis': hypothesis,
            'confidence_level': confidence,
            'potential_causes': potential_causes,
            'change_magnitude': f"{change_pct:+.1f}%",
            'data_sources': 'Time series analysis of primary climate variables'
        }
    
    def generate_risk_assessment(self, scenario: str,
                                projection_data: Dict) -> Dict:
        """
        Generate risk assessment for climate scenarios
        """
        risk_levels = {
            'low': 'Minimal coastal impact expected. Standard adaptation measures sufficient.',
            'moderate': 'Moderate coastal vulnerability. Enhanced monitoring and adaptive planning recommended.',
            'high': 'Significant coastal risk. Immediate adaptation strategies required.',
            'extreme': 'Critical coastal threat. Emergency response protocols necessary.'
        }
        
        scenario_lower = scenario.lower()
        assessment = risk_levels.get(scenario_lower, 'Assessment requires additional data.')
        
        observation = f"Scenario analysis for {scenario.upper()} emissions pathway completed."
        
        hypothesis = f"{assessment} Risk magnitude correlates with acceleration in thermal expansion and cryospheric contributions."
        
        return {
            'observation': observation,
            'hypothesis': hypothesis,
            'confidence_level': 'MODERATE',
            'scenario': scenario,
            'risk_assessment': assessment,
            'data_sources': 'Scenario simulation engine, historical trend analysis'
        }
    
    def _generate_observation(self, date: pd.Timestamp, 
                            acceleration: float,
                            context: Dict) -> str:
        """Generate scientific observation statement"""
        year = date.year
        direction = "positive" if acceleration > 0 else "negative"
        magnitude = "substantial" if abs(acceleration) > 0.5 else "moderate"
        
        return f"Acceleration event detected in {year} with {magnitude} {direction} second derivative ({acceleration:.4f}). Event exceeds historical variability threshold."
    
    def _generate_hypothesis(self, acceleration: float, context: Dict) -> str:
        """Generate scientific hypothesis"""
        if acceleration > 0.3:
            return "Hypothesis: Acceleration driven by compounding effects of thermal expansion and accelerated ice mass loss. Positive feedback mechanisms may be active."
        elif acceleration > 0:
            return "Hypothesis: Moderate acceleration consistent with sustained greenhouse gas forcing. Linear response to temperature increase."
        else:
            return "Hypothesis: Deceleration may indicate temporary stabilization or oscillatory behavior in climate system. Requires sustained monitoring."
    
    def _calculate_confidence(self, context: Dict) -> str:
        """Calculate confidence level"""
        data_quality = context.get('data_quality', 0.8)
        sample_size = context.get('sample_size', 100)
        
        if data_quality > 0.9 and sample_size > 200:
            return 'HIGH'
        elif data_quality > 0.7 and sample_size > 100:
            return 'MODERATE'
        else:
            return 'LOW'
    
    def _identify_data_sources(self, context: Dict) -> str:
        """Identify data sources used"""
        sources = []
        if context.get('has_sea_level'):
            sources.append('NOAA PODAAC sea level dataset')
        if context.get('has_temperature'):
            sources.append('NASA GISS temperature records')
        if context.get('has_co2'):
            sources.append('Mauna Loa CO2 observations')
        
        return ', '.join(sources) if sources else 'Integrated climate datasets'
    
    def _interpret_correlation_strength(self, corr: float) -> str:
        """Interpret correlation strength"""
        if corr > 0.9:
            return "very strong"
        elif corr > 0.7:
            return "strong"
        elif corr > 0.5:
            return "moderate"
        elif corr > 0.3:
            return "weak"
        else:
            return "very weak"
    
    def _generate_correlation_hypothesis(self, var1: str, var2: str, corr: float) -> str:
        """Generate hypothesis for correlation"""
        if 'temperature' in var1.lower() and 'sea' in var2.lower():
            if corr > 0.7:
                return "Hypothesis: Strong temperature-sea level coupling indicates dominant thermal expansion mechanism. Ice sheet contributions provide additional forcing."
            else:
                return "Hypothesis: Temperature influences sea level through thermal expansion. Regional ocean dynamics introduce variability."
        
        elif 'co2' in var1.lower() and 'temperature' in var2.lower():
            if corr > 0.8:
                return "Hypothesis: CO2 acts as primary driver of global temperature increase through radiative forcing. Relationship demonstrates clear anthropogenic signal."
            else:
                return "Hypothesis: CO2-temperature coupling evident. Natural variability and climate system inertia introduce lag effects."
        
        return f"Hypothesis: {var1} and {var2} demonstrate physical coupling through climate system interactions."
    
    def _assess_correlation_confidence(self, corr: float, p_value: float) -> str:
        """Assess confidence in correlation"""
        if abs(corr) > 0.7 and p_value < 0.01:
            return 'HIGH'
        elif abs(corr) > 0.5 and p_value < 0.05:
            return 'MODERATE'
        else:
            return 'LOW'
    
    def _interpret_cai_value(self, value: float) -> str:
        """Interpret Climate Acceleration Index value"""
        if value > 75:
            return "Critical acceleration phase. System demonstrates rapid non-linear response."
        elif value > 50:
            return "Elevated acceleration. Monitoring required for potential regime shift."
        elif value > 25:
            return "Moderate acceleration within expected variability range."
        else:
            return "Low acceleration or stabilization phase."
    
    def _assess_cai_implications(self, value: float) -> str:
        """Assess implications of CAI value"""
        if value > 75:
            return "Immediate policy response warranted. Coastal adaptation strategies require acceleration."
        elif value > 50:
            return "Enhanced monitoring and adaptive planning recommended."
        else:
            return "Continued observation within standard climate monitoring protocols."
    
    def _interpret_cvi_value(self, value: float) -> str:
        """Interpret Coastal Vulnerability Index"""
        if value > 80:
            return "Critical vulnerability level. High-risk coastal zones."
        elif value > 60:
            return "Elevated vulnerability. Moderate-risk assessment."
        elif value > 40:
            return "Moderate vulnerability. Standard risk protocols."
        else:
            return "Low vulnerability. Baseline monitoring adequate."
    
    def _identify_shift_causes(self, date: pd.Timestamp) -> List[str]:
        """Identify potential causes of regime shift"""
        year = date.year
        causes = []
        
        # Known climate events
        if 1997 <= year <= 1998:
            causes.append("Strong El Niño event")
        if 2010 <= year <= 2016:
            causes.append("Accelerated ice sheet dynamics")
        if year >= 2015:
            causes.append("Sustained atmospheric warming")
        
        if not causes:
            causes.append("Natural climate variability")
            causes.append("Cumulative greenhouse gas forcing")
        
        return causes
