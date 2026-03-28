"""
Oceanic Sentinel - ML Forecast Module
Machine learning forecasting with Prophet and ARIMA
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple
import logging

logger = logging.getLogger(__name__)

try:
    from prophet import Prophet
    PROPHET_AVAILABLE = True
except ImportError:
    PROPHET_AVAILABLE = False
    logger.warning("Prophet not available")

try:
    from statsmodels.tsa.arima.model import ARIMA
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    ARIMA_AVAILABLE = True
except ImportError:
    ARIMA_AVAILABLE = False
    logger.warning("ARIMA not available")


class MLForecast:
    """Machine learning forecasting system"""
    
    def __init__(self):
        self.models = {}
        self.forecasts = {}
    
    def forecast_with_prophet(self, df: pd.DataFrame, column: str,
                            periods: int = 360) -> Tuple[pd.DataFrame, Dict]:
        """
        Forecast using Facebook Prophet
        Returns forecasts and model performance metrics
        """
        if not PROPHET_AVAILABLE:
            logger.error("Prophet not available")
            return pd.DataFrame(), {}
        
        try:
            # Prepare data for Prophet
            prophet_df = df.reset_index()
            prophet_df = prophet_df.rename(columns={df.index.name or 'date': 'ds', column: 'y'})
            prophet_df = prophet_df[['ds', 'y']].dropna()
            
            # Configure and fit model
            model = Prophet(
                yearly_seasonality=True,
                weekly_seasonality=False,
                daily_seasonality=False,
                changepoint_prior_scale=0.05,
                seasonality_prior_scale=10.0
            )
            
            model.fit(prophet_df)
            
            # Generate forecast
            future = model.make_future_dataframe(periods=periods, freq='M')
            forecast = model.predict(future)
            
            # Calculate metrics on historical data
            metrics = self._calculate_forecast_metrics(
                prophet_df['y'].values,
                forecast[forecast['ds'].isin(prophet_df['ds'])]['yhat'].values
            )
            
            self.models['prophet'] = model
            
            logger.info(f"Prophet forecast generated: {periods} periods")
            return forecast, metrics
            
        except Exception as e:
            logger.error(f"Prophet forecasting failed: {e}")
            return pd.DataFrame(), {}
    
    def forecast_with_arima(self, df: pd.DataFrame, column: str,
                          periods: int = 360,
                          order: Tuple[int, int, int] = (2, 1, 2)) -> Tuple[pd.DataFrame, Dict]:
        """
        Forecast using ARIMA model
        Returns forecasts and model performance metrics
        """
        if not ARIMA_AVAILABLE:
            logger.error("ARIMA not available")
            return pd.DataFrame(), {}
        
        try:
            # Prepare data
            series = df[column].dropna()
            
            # Fit ARIMA model
            model = ARIMA(series, order=order)
            fitted_model = model.fit()
            
            # Generate forecast
            forecast_result = fitted_model.forecast(steps=periods)
            
            # Get confidence intervals
            forecast_df = fitted_model.get_forecast(steps=periods)
            conf_int = forecast_df.conf_int()
            
            # Prepare results
            last_date = series.index[-1]
            future_dates = pd.date_range(start=last_date, periods=periods + 1, freq='M')[1:]
            
            results = pd.DataFrame({
                'date': future_dates,
                'forecast': forecast_result.values,
                'lower': conf_int.iloc[:, 0].values,
                'upper': conf_int.iloc[:, 1].values
            })
            results.set_index('date', inplace=True)
            
            # Calculate metrics
            fitted_values = fitted_model.fittedvalues
            metrics = self._calculate_forecast_metrics(
                series.values[-len(fitted_values):],
                fitted_values.values
            )
            
            metrics['aic'] = fitted_model.aic
            metrics['bic'] = fitted_model.bic
            
            self.models['arima'] = fitted_model
            
            logger.info(f"ARIMA forecast generated: {periods} periods")
            return results, metrics
            
        except Exception as e:
            logger.error(f"ARIMA forecasting failed: {e}")
            return pd.DataFrame(), {}
    
    def compare_models(self, df: pd.DataFrame, column: str,
                      test_size: int = 120) -> Dict:
        """
        Compare Prophet and ARIMA performance on test data
        """
        if len(df) < test_size + 120:
            logger.warning("Insufficient data for model comparison")
            return {}
        
        # Split data
        train = df.iloc[:-test_size]
        test = df.iloc[-test_size:]
        
        results = {}
        
        # Prophet comparison
        if PROPHET_AVAILABLE:
            prophet_forecast, _ = self.forecast_with_prophet(train, column, test_size)
            if not prophet_forecast.empty:
                prophet_predictions = prophet_forecast.tail(test_size)['yhat'].values
                results['prophet'] = self._calculate_forecast_metrics(
                    test[column].values,
                    prophet_predictions
                )
        
        # ARIMA comparison
        if ARIMA_AVAILABLE:
            arima_forecast, _ = self.forecast_with_arima(train, column, test_size)
            if not arima_forecast.empty:
                arima_predictions = arima_forecast['forecast'].values
                results['arima'] = self._calculate_forecast_metrics(
                    test[column].values,
                    arima_predictions
                )
        
        return results
    
    def _calculate_forecast_metrics(self, actual: np.ndarray, 
                                   predicted: np.ndarray) -> Dict:
        """Calculate forecast accuracy metrics"""
        # Ensure same length
        min_len = min(len(actual), len(predicted))
        actual = actual[:min_len]
        predicted = predicted[:min_len]
        
        # Remove any NaN values
        mask = ~(np.isnan(actual) | np.isnan(predicted))
        actual = actual[mask]
        predicted = predicted[mask]
        
        if len(actual) == 0:
            return {}
        
        # Calculate metrics
        mae = np.mean(np.abs(actual - predicted))
        rmse = np.sqrt(np.mean((actual - predicted) ** 2))
        mape = np.mean(np.abs((actual - predicted) / np.abs(actual))) * 100
        
        # R-squared
        ss_res = np.sum((actual - predicted) ** 2)
        ss_tot = np.sum((actual - np.mean(actual)) ** 2)
        r2 = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0
        
        return {
            'mae': float(mae),
            'rmse': float(rmse),
            'mape': float(mape),
            'r2': float(r2),
            'n_samples': len(actual)
        }
    
    def generate_ensemble_forecast(self, df: pd.DataFrame, column: str,
                                  periods: int = 360) -> pd.DataFrame:
        """
        Generate ensemble forecast combining Prophet and ARIMA
        """
        forecasts = []
        
        # Prophet forecast
        if PROPHET_AVAILABLE:
            prophet_result, _ = self.forecast_with_prophet(df, column, periods)
            if not prophet_result.empty:
                forecasts.append(prophet_result.tail(periods)['yhat'].values)
        
        # ARIMA forecast
        if ARIMA_AVAILABLE:
            arima_result, _ = self.forecast_with_arima(df, column, periods)
            if not arima_result.empty:
                forecasts.append(arima_result['forecast'].values)
        
        if not forecasts:
            return pd.DataFrame()
        
        # Combine forecasts
        ensemble_mean = np.mean(forecasts, axis=0)
        ensemble_std = np.std(forecasts, axis=0)
        
        # Create result dataframe
        last_date = df.index[-1]
        future_dates = pd.date_range(start=last_date, periods=periods + 1, freq='M')[1:]
        
        result = pd.DataFrame({
            'date': future_dates,
            'ensemble_forecast': ensemble_mean,
            'ensemble_std': ensemble_std,
            'lower_bound': ensemble_mean - 1.96 * ensemble_std,
            'upper_bound': ensemble_mean + 1.96 * ensemble_std
        })
        result.set_index('date', inplace=True)
        
        return result
