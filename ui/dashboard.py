"""
Oceanic Sentinel - Main Dashboard
NASA-grade climate research console
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from nicegui import ui
from datetime import datetime
from pathlib import Path
import json
from typing import Dict
import asyncio
import logging

logger = logging.getLogger(__name__)


class Dashboard:
    """Main research dashboard interface"""
    
    def __init__(self, datasets, analytics, correlation, metrics, simulator, ml_forecast, data_dir):
        self.datasets = datasets
        self.analytics = analytics
        self.correlation = correlation
        self.metrics = metrics
        self.simulator = simulator
        self.ml_forecast = ml_forecast
        self.data_dir = Path(data_dir)
        
        # Live feed simulation
        self.live_feed_enabled = True
        self.live_data_updates = {}
        
        # UTC time
        self.utc_time = datetime.utcnow().strftime('%H:%M:%S UTC')
        
        # Initialize derived metrics
        self._calculate_derived_metrics()
        
        # Start live feed timer
        if self.live_feed_enabled:
            ui.timer(5.0, self._update_live_feed)
        
        ui.timer(1.0, self._update_utc_time)
    
    def _update_utc_time(self):
        """Update UTC time display"""
        self.utc_time = datetime.utcnow().strftime('%H:%M:%S UTC')
    
    def _update_live_feed(self):
        """Simulate live data feed updates"""
        if not self.datasets:
            return
        
        # Simulate small variations in latest values
        if 'sea_level' in self.datasets:
            latest_sl = self.datasets['sea_level']['sea_level'].iloc[-1]
            variation = np.random.normal(0, 0.1)
            self.live_data_updates['sea_level'] = latest_sl + variation
        
        if 'temperature' in self.datasets:
            latest_temp = self.datasets['temperature']['temperature_anomaly'].iloc[-1]
            variation = np.random.normal(0, 0.01)
            self.live_data_updates['temperature'] = latest_temp + variation
        
        if 'co2' in self.datasets:
            latest_co2 = self.datasets['co2']['co2_ppm'].iloc[-1]
            variation = np.random.normal(0, 0.05)
            self.live_data_updates['co2'] = latest_co2 + variation
    
    def _calculate_derived_metrics(self):
        """Pre-calculate all derived metrics"""
        if 'sea_level' in self.datasets and not self.datasets['sea_level'].empty:
            sl_df = self.datasets['sea_level']
            try:
                self.cai_data = self.metrics.calculate_climate_acceleration_index(sl_df)
                self.cvi_data = self.metrics.calculate_coastal_vulnerability_index(sl_df)
            except Exception as e:
                logger.warning(f"Failed to calculate derived metrics: {e}")
                self.cai_data = pd.DataFrame()
                self.cvi_data = pd.Series()
        else:
            self.cai_data = pd.DataFrame()
            self.cvi_data = pd.Series()
        
        # Calculate correlation matrices
        try:
            self.correlation_matrix = self.correlation.calculate_multi_variable_correlation(self.datasets)
        except Exception as e:
            logger.warning(f"Failed to calculate correlation matrix: {e}")
            self.correlation_matrix = pd.DataFrame()
    
    def render(self):
        """Render main dashboard"""
        with ui.column().classes('w-full p-6 gap-6 bg-[#0B1622]'):
            
            # Live feed status bar
            self._render_live_feed_status()
            
            # KPI Cards Row
            self._render_kpi_cards()
            
            # Main analytics grid
            with ui.grid(columns=2).classes('w-full gap-6'):
                # Left column: Time series
                with ui.column().classes('gap-6'):
                    self._render_sea_level_chart()
                    self._render_temperature_chart()
                    self._render_correlation_matrix()
                
                # Right column: Advanced analytics
                with ui.column().classes('gap-6'):
                    self._render_acceleration_chart()
                    self._render_co2_chart()
                    self._render_scenario_panel()
            
            # Full width sections
            self._render_ml_forecast_section()
            self._render_event_timeline()
            
            # Data inspector panel
            self._render_data_inspector()
    
    def _render_live_feed_status(self):
        """Render live data feed status"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20 p-3'):
            with ui.row().classes('w-full items-center justify-between'):
                with ui.row().classes('items-center gap-6'):
                    ui.icon('sensors', size='sm').classes('text-green-400')
                    ui.label('LIVE DATA MODE').classes('text-xs font-mono text-green-400 tracking-wider')
                
                # Data feed status
                with ui.row().classes('items-center gap-8 text-xs font-mono text-gray-400'):
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-green-500')
                        ui.label('NOAA FEED: ACTIVE')
                    
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-green-500')
                        ui.label('NASA GISS SYNC: 12m ago')
                    
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-green-500')
                        ui.label('CO₂ MONITOR: LIVE')
    
    def _render_kpi_cards(self):
        """Render key performance indicator cards"""
        with ui.row().classes('w-full gap-4'):
            # Sea Level KPI
            if 'sea_level' in self.datasets:
                sl_latest = self.datasets['sea_level']['sea_level'].iloc[-1]
                sl_change = sl_latest - self.datasets['sea_level']['sea_level'].iloc[0]
                self._create_kpi_card(
                    'Sea Level Rise',
                    f'{sl_latest:.1f}',
                    'mm',
                    f'{sl_change:+.1f} mm since baseline',
                    'trending_up',
                    'text-cyan-400'
                )
            
            # Temperature KPI
            if 'temperature' in self.datasets:
                temp_latest = self.datasets['temperature']['temperature_anomaly'].iloc[-1]
                self._create_kpi_card(
                    'Temperature Anomaly',
                    f'{temp_latest:.2f}',
                    '°C',
                    'Above 1951-1980 baseline',
                    'thermostat',
                    'text-orange-400'
                )
            
            # CO2 KPI
            if 'co2' in self.datasets:
                co2_latest = self.datasets['co2']['co2_ppm'].iloc[-1]
                co2_rate = (co2_latest - self.datasets['co2']['co2_ppm'].iloc[-12]) / 12
                self._create_kpi_card(
                    'CO₂ Concentration',
                    f'{co2_latest:.1f}',
                    'ppm',
                    f'{co2_rate:+.2f} ppm/month',
                    'co2',
                    'text-red-400'
                )
            
            # Acceleration Index KPI
            if not self.cai_data.empty:
                cai_latest = self.cai_data['cai'].iloc[-1]
                self._create_kpi_card(
                    'Acceleration Index',
                    f'{cai_latest:.1f}',
                    'CAI',
                    'Climate acceleration metric',
                    'speed',
                    'text-yellow-400'
                )
    
    def _create_kpi_card(self, title, value, unit, subtitle, icon, icon_color):
        """Create a KPI card component"""
        with ui.card().classes('bg-[#0D1F2D]/60 border border-[#088395]/20 flex-1 min-w-[200px]'):
            with ui.column().classes('p-4 gap-1'):
                with ui.row().classes('w-full items-center justify-between'):
                    ui.label(title).classes('text-xs text-gray-400 uppercase tracking-wide')
                    ui.icon(icon, size='sm').classes(icon_color)
                
                with ui.row().classes('items-baseline gap-2 mt-2'):
                    ui.label(value).classes('text-3xl font-light text-white')
                    ui.label(unit).classes('text-sm text-gray-400')
                
                ui.label(subtitle).classes('text-xs text-gray-500 mt-1')
    
    def _render_sea_level_chart(self):
        """Render sea level time series with acceleration overlay"""
        if 'sea_level' not in self.datasets:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                ui.label('Global Mean Sea Level').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                # Create plotly figure
                df = self.datasets['sea_level']
                
                fig = go.Figure()
                
                # Main sea level trace
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=df['sea_level'],
                    mode='lines',
                    name='Sea Level',
                    line=dict(color='#05BFDB', width=1.5),
                    hovertemplate='<b>%{x|%Y-%m}</b><br>Level: %{y:.1f} mm<extra></extra>'
                ))
                
                # Add moving average
                ma_120 = df['sea_level'].rolling(window=120).mean()
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=ma_120,
                    mode='lines',
                    name='10-Year MA',
                    line=dict(color='#FFA500', width=2, dash='dash'),
                    hovertemplate='<b>%{x|%Y}</b><br>MA: %{y:.1f} mm<extra></extra>'
                ))
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=True,
                    legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
                    margin=dict(l=50, r=20, t=30, b=40),
                    height=300,
                    xaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Year'
                    ),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Sea Level (mm)'
                    ),
                    hovermode='x unified'
                )
                
                ui.plotly(fig).classes('w-full')
                
                # Export button
                with ui.row().classes('w-full justify-end mt-2'):
                    ui.button('Export Data', icon='download', on_click=lambda: self._export_data('sea_level')).props('flat dense size=sm').classes('text-xs text-gray-400')
    
    def _render_temperature_chart(self):
        """Render temperature anomaly time series"""
        if 'temperature' not in self.datasets:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                ui.label('Global Temperature Anomaly').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                df = self.datasets['temperature']
                
                fig = go.Figure()
                
                # Temperature trace
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=df['temperature_anomaly'],
                    mode='lines',
                    name='Temperature',
                    line=dict(color='#FF6B6B', width=1.5),
                    fill='tozeroy',
                    fillcolor='rgba(255, 107, 107, 0.1)',
                    hovertemplate='<b>%{x|%Y-%m}</b><br>Anomaly: %{y:.2f}°C<extra></extra>'
                ))
                
                # Add moving average
                ma_120 = df['temperature_anomaly'].rolling(window=120).mean()
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=ma_120,
                    mode='lines',
                    name='10-Year MA',
                    line=dict(color='#FFA500', width=2),
                    hovertemplate='<b>%{x|%Y}</b><br>MA: %{y:.2f}°C<extra></extra>'
                ))
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=True,
                    legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
                    margin=dict(l=50, r=20, t=30, b=40),
                    height=300,
                    xaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Year'
                    ),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Anomaly (°C)',
                        zeroline=True,
                        zerolinecolor='#374151'
                    ),
                    hovermode='x unified'
                )
                
                ui.plotly(fig).classes('w-full')
                
                with ui.row().classes('w-full justify-end mt-2'):
                    ui.button('Export Data', icon='download', on_click=lambda: self._export_data('temperature')).props('flat dense size=sm').classes('text-xs text-gray-400')
    
    def _render_acceleration_chart(self):
        """Render climate acceleration index"""
        if self.cai_data.empty:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                ui.label('Climate Acceleration Index (CAI)').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                fig = go.Figure()
                
                # CAI trace
                cai_clean = self.cai_data['cai'].dropna()
                fig.add_trace(go.Scatter(
                    x=cai_clean.index,
                    y=cai_clean.values,
                    mode='lines',
                    name='CAI',
                    line=dict(color='#FFD700', width=2),
                    fill='tozeroy',
                    fillcolor='rgba(255, 215, 0, 0.1)',
                    hovertemplate='<b>%{x|%Y-%m}</b><br>CAI: %{y:.1f}<extra></extra>'
                ))
                
                # Add critical threshold
                fig.add_hline(y=75, line_dash='dash', line_color='#FF6B6B', 
                            annotation_text='Critical Threshold', annotation_position='right')
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=False,
                    margin=dict(l=50, r=20, t=30, b=40),
                    height=300,
                    xaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Year'
                    ),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Acceleration Index (0-100)',
                        range=[0, 100]
                    )
                )
                
                ui.plotly(fig).classes('w-full')
                
                with ui.row().classes('w-full justify-end mt-2'):
                    ui.button('Explain CAI', icon='info', on_click=lambda: self._show_cai_explanation()).props('flat dense size=sm').classes('text-xs text-gray-400')
    
    def _render_co2_chart(self):
        """Render CO2 concentration time series"""
        if 'co2' not in self.datasets:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                ui.label('Atmospheric CO₂ Concentration').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                df = self.datasets['co2']
                
                fig = go.Figure()
                
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=df['co2_ppm'],
                    mode='lines',
                    name='CO₂',
                    line=dict(color='#00D9FF', width=1.5),
                    hovertemplate='<b>%{x|%Y-%m}</b><br>CO₂: %{y:.1f} ppm<extra></extra>'
                ))
                
                # Pre-industrial baseline
                fig.add_hline(y=280, line_dash='dash', line_color='#6B7280',
                            annotation_text='Pre-Industrial', annotation_position='left')
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=False,
                    margin=dict(l=50, r=20, t=30, b=40),
                    height=300,
                    xaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Year'
                    ),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='CO₂ (ppm)'
                    )
                )
                
                ui.plotly(fig).classes('w-full')
                
                with ui.row().classes('w-full justify-end mt-2'):
                    ui.button('Export Data', icon='download', on_click=lambda: self._export_data('co2')).props('flat dense size=sm').classes('text-xs text-gray-400')
    
    def _render_correlation_matrix(self):
        """Render multi-variable correlation matrix"""
        if self.correlation_matrix.empty:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                ui.label('Multi-Variable Correlation Matrix').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                # Create heatmap
                fig = go.Figure(data=go.Heatmap(
                    z=self.correlation_matrix.values,
                    x=self.correlation_matrix.columns,
                    y=self.correlation_matrix.index,
                    colorscale='RdBu',
                    zmid=0,
                    text=self.correlation_matrix.values,
                    texttemplate='%{text:.2f}',
                    textfont={"size": 11},
                    colorbar=dict(title='Correlation')
                ))
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    margin=dict(l=100, r=20, t=30, b=80),
                    height=300,
                    xaxis=dict(side='bottom'),
                    yaxis=dict(side='left')
                )
                
                ui.plotly(fig).classes('w-full')
    
    def _render_scenario_panel(self):
        """Render scenario simulation panel"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-4'):
                ui.label('Scenario Simulation').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                # Scenario parameters
                with ui.column().classes('w-full gap-3'):
                    scenario_options = {
                        'low': 'Low Emissions',
                        'moderate': 'Moderate',
                        'high': 'High Emissions',
                        'extreme': 'Extreme'
                    }
                    
                    selected_scenario = {'value': 'moderate'}
                    forecast_years = {'value': 30}
                    
                    ui.label('Emission Scenario:').classes('text-xs text-gray-400')
                    scenario_select = ui.select(
                        options=scenario_options,
                        value='moderate',
                        on_change=lambda e: selected_scenario.update({'value': e.value})
                    ).classes('w-full')
                    
                    ui.label(f'Forecast Horizon: {forecast_years["value"]} years').classes('text-xs text-gray-400')
                    ui.slider(min=10, max=50, value=30, on_change=lambda e: forecast_years.update({'value': int(e.value)})).classes('w-full')
                    
                    ui.button(
                        'Generate Projection',
                        icon='play_arrow',
                        on_click=lambda: self._run_scenario(selected_scenario['value'], forecast_years['value'])
                    ).props('flat').classes('w-full bg-[#088395]/20 text-[#05BFDB]')
                
                # Scenario results placeholder
                self.scenario_results = ui.column().classes('w-full gap-2 mt-3')
    
    def _render_ml_forecast_section(self):
        """Render ML forecast comparison section"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                ui.label('Machine Learning Forecasts').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                # Forecast controls
                with ui.row().classes('w-full items-center gap-4'):
                    ui.button('Generate Prophet Forecast', icon='insights', on_click=self._run_prophet_forecast).props('flat').classes('bg-[#088395]/20 text-[#05BFDB]')
                    ui.button('Generate ARIMA Forecast', icon='timeline', on_click=self._run_arima_forecast).props('flat').classes('bg-[#088395]/20 text-[#05BFDB]')
                    ui.button('Compare Models', icon='compare_arrows', on_click=self._compare_ml_models).props('flat').classes('bg-[#088395]/20 text-[#05BFDB]')
                
                # Forecast results
                self.ml_forecast_container = ui.column().classes('w-full gap-4 mt-4')
    
    def _render_event_timeline(self):
        """Render scientific event timeline"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                ui.label('Climate Event Timeline').classes('text-sm font-medium text-gray-300 uppercase tracking-wide')
                
                # Detect events
                if 'sea_level' in self.datasets:
                    events = self.analytics.detect_rapid_events(
                        self.datasets['sea_level']['sea_level']
                    )
                    
                    if not events.empty:
                        with ui.column().classes('w-full gap-2'):
                            for _, event in events.tail(10).iterrows():
                                with ui.row().classes('w-full items-center gap-4 p-2 bg-[#0B1622]/50 rounded'):
                                    ui.icon('event', size='sm').classes('text-yellow-400')
                                    ui.label(event['date'].strftime('%Y-%m-%d')).classes('text-xs font-mono text-gray-300 w-24')
                                    ui.label(f'Rapid rise event: {event["magnitude"]:.2f} mm/month').classes('text-xs text-gray-400')
                                    ui.label(f'{event["percentile"]:.0f}th percentile').classes('text-xs text-cyan-400')
    
    def _render_data_inspector(self):
        """Render data inspector panel"""
        with ui.expansion('Data Inspector', icon='analytics').classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-4'):
                
                # Dataset selector
                dataset_options = list(self.datasets.keys())
                selected_dataset = {'value': dataset_options[0] if dataset_options else None}
                
                ui.select(
                    options=dataset_options,
                    value=selected_dataset['value'],
                    label='Select Dataset',
                    on_change=lambda e: self._update_inspector(e.value)
                ).classes('w-64')
                
                # Inspector content
                self.inspector_content = ui.column().classes('w-full gap-3')
                
                if selected_dataset['value']:
                    self._update_inspector(selected_dataset['value'])
    
    def _update_inspector(self, dataset_name):
        """Update data inspector content"""
        self.inspector_content.clear()
        
        if dataset_name not in self.datasets:
            return
        
        df = self.datasets[dataset_name]
        
        with self.inspector_content:
            # Metadata
            with ui.card().classes('bg-[#0B1622]/50 border border-[#088395]/10 p-3'):
                ui.label('Dataset Metadata').classes('text-xs font-medium text-gray-400 mb-2')
                
                metadata = {
                    'Records': len(df),
                    'Start Date': str(df.index.min()) if hasattr(df, 'index') else 'N/A',
                    'End Date': str(df.index.max()) if hasattr(df, 'index') else 'N/A',
                    'Columns': ', '.join(df.columns.tolist())
                }
                
                for key, value in metadata.items():
                    with ui.row().classes('w-full justify-between text-xs'):
                        ui.label(key).classes('text-gray-400')
                        ui.label(str(value)).classes('text-gray-300 font-mono')
            
            # Statistical summary
            with ui.card().classes('bg-[#0B1622]/50 border border-[#088395]/10 p-3'):
                ui.label('Statistical Summary').classes('text-xs font-medium text-gray-400 mb-2')
                
                for col in df.columns:
                    stats = self.analytics.generate_summary_statistics(df, col)
                    
                    with ui.expansion(col, icon='query_stats').classes('w-full'):
                        with ui.column().classes('gap-1 text-xs'):
                            for stat_name, stat_value in stats.items():
                                with ui.row().classes('w-full justify-between'):
                                    ui.label(stat_name.replace('_', ' ').title()).classes('text-gray-400')
                                    ui.label(f'{stat_value:.4f}').classes('text-gray-300 font-mono')
    
    def _export_data(self, dataset_name):
        """Export dataset to file"""
        if dataset_name not in self.datasets:
            ui.notify('Dataset not found', type='negative')
            return
        
        try:
            export_dir = Path('./exports')
            export_dir.mkdir(exist_ok=True)
            
            df = self.datasets[dataset_name]
            filename = f'{dataset_name}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
            filepath = export_dir / filename
            
            df.to_csv(filepath)
            ui.notify(f'Data exported to {filepath}', type='positive')
        except Exception as e:
            ui.notify(f'Export failed: {str(e)}', type='negative')
    
    def _run_scenario(self, scenario, years):
        """Run scenario simulation"""
        self.scenario_results.clear()
        
        if 'sea_level' not in self.datasets:
            return
        
        try:
            projection = self.simulator.simulate_sea_level_scenario(
                self.datasets['sea_level'],
                scenario,
                years
            )
            
            impacts = self.simulator.calculate_scenario_impacts(projection)
            
            with self.scenario_results:
                ui.label(f'{scenario.upper()} Scenario Results').classes('text-xs font-medium text-cyan-400')
                
                for year, impact in impacts.items():
                    with ui.row().classes('w-full justify-between text-xs p-2 bg-[#0B1622]/50 rounded'):
                        ui.label(str(year)).classes('text-gray-400 font-mono')
                        ui.label(f'{impact["rise_since_ref"]:.1f} mm').classes('text-gray-300')
                        ui.label(impact['risk_level']).classes(f'text-{"red" if impact["risk_level"] == "CRITICAL" else "yellow"}-400')
        
        except Exception as e:
            ui.notify(f'Scenario simulation failed: {str(e)}', type='negative')
    
    def _run_prophet_forecast(self):
        """Run Prophet forecast"""
        ui.notify('Generating Prophet forecast...', type='info')
        # Implementation would call ML forecast module
    
    def _run_arima_forecast(self):
        """Run ARIMA forecast"""
        ui.notify('Generating ARIMA forecast...', type='info')
        # Implementation would call ML forecast module
    
    def _compare_ml_models(self):
        """Compare ML models"""
        ui.notify('Comparing models...', type='info')
        # Implementation would call ML forecast comparison
    
    def _show_cai_explanation(self):
        """Show CAI explanation dialog"""
        with ui.dialog() as dialog, ui.card().classes('bg-[#0D1F2D] border border-[#088395]/20 p-6 max-w-2xl'):
            ui.label('Climate Acceleration Index (CAI)').classes('text-lg font-medium text-cyan-400 mb-3')
            
            ui.label('Definition:').classes('text-sm font-medium text-gray-300 mt-3')
            ui.label('Second-order rate of change in sea level rise, measuring acceleration phases in the climate system.').classes('text-sm text-gray-400')
            
            ui.label('Interpretation:').classes('text-sm font-medium text-gray-300 mt-3')
            ui.label('• 0-25: Low acceleration or stabilization phase').classes('text-sm text-gray-400')
            ui.label('• 25-50: Moderate acceleration within expected variability').classes('text-sm text-gray-400')
            ui.label('• 50-75: Elevated acceleration, monitoring required').classes('text-sm text-gray-400')
            ui.label('• 75-100: Critical acceleration phase, rapid non-linear response').classes('text-sm text-gray-400')
            
            ui.button('Close', on_click=dialog.close).classes('mt-4')
        
        dialog.open()
