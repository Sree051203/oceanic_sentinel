"""
Oceanic Sentinel - Predictive Threshold Alert Module
Forecast-driven alert mechanism based on model predictions
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class PredictiveAlertSystem:
    """Forecast-driven alert mechanism for climate thresholds"""
    
    def __init__(self):
        # Alert thresholds (mm above baseline)
        self.thresholds = {
            'watch': 150,      # Watch level
            'warning': 200,    # Warning level
            'danger': 250,     # Danger level
            'critical': 300    # Critical level
        }
        
        # Alert history
        self.active_alerts = []
        self.alert_history = []
        
    def evaluate_prediction(self, predicted_gmsl: float, 
                          prediction_year: int,
                          confidence_interval: Tuple[float, float] = None) -> Dict:
        """
        Evaluate predicted GMSL and trigger alerts if thresholds exceeded
        
        Args:
            predicted_gmsl: Predicted global mean sea level (mm)
            prediction_year: Year of prediction
            confidence_interval: (lower, upper) bounds
        
        Returns:
            Alert information dictionary
        """
        alert = {
            'timestamp': datetime.now(),
            'prediction_year': prediction_year,
            'predicted_value': predicted_gmsl,
            'confidence_interval': confidence_interval,
            'level': 'normal',
            'message': '',
            'actions': [],
            'severity_score': 0
        }
        
        # Determine alert level
        if predicted_gmsl >= self.thresholds['critical']:
            alert['level'] = 'critical'
            alert['message'] = f'CRITICAL: Predicted sea level of {predicted_gmsl:.1f}mm exceeds critical threshold by {prediction_year}'
            alert['actions'] = [
                'Immediate adaptation measures required',
                'Emergency coastal protection protocols',
                'Population displacement planning necessary'
            ]
            alert['severity_score'] = 100
            
        elif predicted_gmsl >= self.thresholds['danger']:
            alert['level'] = 'danger'
            alert['message'] = f'DANGER: Predicted sea level of {predicted_gmsl:.1f}mm in danger zone by {prediction_year}'
            alert['actions'] = [
                'Accelerate coastal infrastructure hardening',
                'Implement enhanced monitoring systems',
                'Initiate community preparedness programs'
            ]
            alert['severity_score'] = 80
            
        elif predicted_gmsl >= self.thresholds['warning']:
            alert['level'] = 'warning'
            alert['message'] = f'WARNING: Predicted sea level of {predicted_gmsl:.1f}mm approaching danger threshold by {prediction_year}'
            alert['actions'] = [
                'Review and update adaptation strategies',
                'Increase monitoring frequency',
                'Begin stakeholder engagement'
            ]
            alert['severity_score'] = 60
            
        elif predicted_gmsl >= self.thresholds['watch']:
            alert['level'] = 'watch'
            alert['message'] = f'WATCH: Predicted sea level of {predicted_gmsl:.1f}mm under observation by {prediction_year}'
            alert['actions'] = [
                'Maintain standard monitoring protocols',
                'Continue vulnerability assessments',
                'Update forecasting models'
            ]
            alert['severity_score'] = 40
        
        else:
            alert['level'] = 'normal'
            alert['message'] = f'NORMAL: Predicted sea level of {predicted_gmsl:.1f}mm within acceptable range'
            alert['actions'] = ['Continue routine monitoring']
            alert['severity_score'] = 20
        
        # Add to active alerts if not normal
        if alert['level'] != 'normal':
            self.active_alerts.append(alert)
            self.alert_history.append(alert)
        
        logger.info(f"Alert evaluation: {alert['level'].upper()} - {alert['message']}")
        
        return alert
    
    def generate_alert_banner_data(self) -> Dict:
        """Generate data for dashboard alert banner"""
        if not self.active_alerts:
            return {
                'show': False,
                'level': 'normal',
                'message': 'No active alerts',
                'color': 'green'
            }
        
        # Get highest severity alert
        highest_alert = max(self.active_alerts, key=lambda x: x['severity_score'])
        
        colors = {
            'critical': 'red',
            'danger': 'red',
            'warning': 'orange',
            'watch': 'yellow',
            'normal': 'green'
        }
        
        return {
            'show': True,
            'level': highest_alert['level'],
            'message': highest_alert['message'],
            'color': colors[highest_alert['level']],
            'actions': highest_alert['actions'],
            'severity_score': highest_alert['severity_score']
        }
    
    def get_risk_notification_panel_data(self) -> List[Dict]:
        """Generate data for risk notification panel"""
        notifications = []
        
        for alert in self.active_alerts[-5:]:  # Last 5 alerts
            notifications.append({
                'timestamp': alert['timestamp'].strftime('%Y-%m-%d %H:%M'),
                'level': alert['level'],
                'prediction_year': alert['prediction_year'],
                'predicted_value': alert['predicted_value'],
                'message': alert['message'],
                'severity_score': alert['severity_score']
            })
        
        return sorted(notifications, key=lambda x: x['severity_score'], reverse=True)
    
    def generate_warning_report_data(self) -> Dict:
        """
        Generate exportable warning report data
        Can be converted to PDF by external library
        """
        report = {
            'generated_at': datetime.now().isoformat(),
            'report_title': 'Oceanic Sentinel - Predictive Threshold Alert Report',
            'executive_summary': {
                'total_active_alerts': len(self.active_alerts),
                'highest_severity': max([a['severity_score'] for a in self.active_alerts]) if self.active_alerts else 0,
                'critical_count': sum(1 for a in self.active_alerts if a['level'] == 'critical'),
                'danger_count': sum(1 for a in self.active_alerts if a['level'] == 'danger'),
                'warning_count': sum(1 for a in self.active_alerts if a['level'] == 'warning')
            },
            'active_alerts': self.get_risk_notification_panel_data(),
            'threshold_definitions': self.thresholds,
            'recommendations': self._generate_recommendations(),
            'metadata': {
                'system': 'Oceanic Sentinel Climate Intelligence Platform',
                'version': '2.4',
                'data_sources': ['NOAA PODAAC', 'NASA GISS', 'IPCC Scenarios']
            }
        }
        
        return report
    
    def _generate_recommendations(self) -> List[str]:
        """Generate actionable recommendations based on alert levels"""
        recommendations = []
        
        if any(a['level'] == 'critical' for a in self.active_alerts):
            recommendations.extend([
                'Immediate emergency coastal protection measures required',
                'Initiate population displacement contingency planning',
                'Accelerate climate adaptation infrastructure development',
                'Establish emergency response coordination protocols'
            ])
        
        if any(a['level'] in ['danger', 'warning'] for a in self.active_alerts):
            recommendations.extend([
                'Enhance coastal monitoring and early warning systems',
                'Update vulnerability assessments for high-risk zones',
                'Increase stakeholder engagement and community preparedness',
                'Review and strengthen coastal infrastructure resilience'
            ])
        
        if any(a['level'] == 'watch' for a in self.active_alerts):
            recommendations.extend([
                'Maintain continuous monitoring of sea level trends',
                'Conduct regular reviews of forecasting model accuracy',
                'Continue long-term adaptation strategy development'
            ])
        
        return recommendations if recommendations else ['Continue standard monitoring protocols']
    
    def clear_alerts(self):
        """Clear all active alerts"""
        self.active_alerts.clear()
        logger.info("All active alerts cleared")
    
    def get_alert_statistics(self) -> Dict:
        """Get statistical summary of alert history"""
        if not self.alert_history:
            return {'total': 0}
        
        return {
            'total': len(self.alert_history),
            'by_level': {
                'critical': sum(1 for a in self.alert_history if a['level'] == 'critical'),
                'danger': sum(1 for a in self.alert_history if a['level'] == 'danger'),
                'warning': sum(1 for a in self.alert_history if a['level'] == 'warning'),
                'watch': sum(1 for a in self.alert_history if a['level'] == 'watch')
            },
            'avg_severity': np.mean([a['severity_score'] for a in self.alert_history])
        }
