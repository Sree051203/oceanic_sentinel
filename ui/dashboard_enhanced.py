"""
Oceanic Sentinel - Enhanced Dashboard (NASA-Grade)
Professional climate research console with advanced visualizations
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


class EnhancedDashboard:
    """Enhanced research dashboard with professional visualizations"""
    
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
        
        # Timeline events (major climate events)
        self.timeline_events = [
            {'year': 1998, 'label': 'Super El Niño', 'color': '#EF4444'},
            {'year': 2005, 'label': 'Accelerated Ice Sheet Loss Detected', 'color': '#F59E0B'},
            {'year': 2012, 'label': 'Arctic Sea Ice Minimum', 'color': '#3B82F6'},
            {'year': 2015, 'label': 'Paris Agreement / Record Year', 'color': '#10B981'},
            {'year': 2016, 'label': 'Hottest Year on Record (at time)', 'color': '#EF4444'},
            {'year': 2020, 'label': 'COVID Emission Dip / Record Heat', 'color': '#8B5CF6'},
            {'year': 2023, 'label': '1.5°C Threshold Breached', 'color': '#F59E0B'}
        ]
        
        # Regional vulnerability data
        self.regional_vulnerability = [
            {'region': 'Southeast Asia', 'population': 187, 'loss': 3408, 'risk': 'CRITICAL'},
            {'region': 'Small Island States', 'population': 65, 'loss': 1208, 'risk': 'CRITICAL'},
            {'region': 'Gulf Coast (US)', 'population': 12.4, 'loss': 1808, 'risk': 'HIGH'},
            {'region': 'Northern Europe', 'population': 28, 'loss': 958, 'risk': 'MODERATE'},
            {'region': 'Eastern Mediterranean', 'population': 18, 'loss': 688, 'risk': 'HIGH'},
            {'region': 'West Africa', 'population': 42, 'loss': 526, 'risk': 'CRITICAL'}
        ]
        
        # Satellite data sources
        self.satellite_sources = [
            {'name': 'NOAA Sea Level Feed', 'status': 'ACTIVE', 'color': 'green'},
            {'name': 'NASA GISS Temp Sync', 'status': 'SYNCING', 'time': '12m ago', 'color': 'orange'},
            {'name': 'Mauna Loa CO₂ Monitor', 'status': 'LIVE', 'color': 'green'},
            {'name': 'GRACE-FO Gravimetry', 'status': 'ACTIVE', 'time': '2h ago', 'color': 'green'},
            {'name': 'Jason-3 Altimetry', 'status': 'ACTIVE', 'time': '45m ago', 'color': 'green'}
        ]
        
        # Initialize derived metrics
        self._calculate_derived_metrics()
        
        # Start timers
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
        
        # Simulate small variations
        if 'sea_level' in self.datasets and not self.datasets['sea_level'].empty:
            latest_sl = self.datasets['sea_level']['sea_level'].iloc[-1]
            variation = np.random.normal(0, 0.1)
            self.live_data_updates['sea_level'] = latest_sl + variation
        
        if 'temperature' in self.datasets and not self.datasets['temperature'].empty:
            latest_temp = self.datasets['temperature']['temperature_anomaly'].iloc[-1]
            variation = np.random.normal(0, 0.01)
            self.live_data_updates['temperature'] = latest_temp + variation
        
        if 'co2' in self.datasets and not self.datasets['co2'].empty:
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
        
        try:
            self.correlation_matrix = self.correlation.calculate_multi_variable_correlation(self.datasets)
        except Exception as e:
            logger.warning(f"Failed to calculate correlation matrix: {e}")
            self.correlation_matrix = pd.DataFrame()
    
    def render(self):
        """Render enhanced dashboard"""
        with ui.column().classes('w-full p-6 gap-6 bg-[#0B1622]'):
            
            # Enhanced live feed status
            self._render_enhanced_live_feed()
            
            # Enhanced KPI cards
            self._render_enhanced_kpi_cards()
            
            # Main content grid
            with ui.column().classes('w-full gap-6'):
                # Sea level chart with side statistics
                with ui.grid(columns='3fr 1fr').classes('w-full gap-6'):
                    # Sea level with timeline annotations (bigger)
                    self._render_annotated_sea_level_chart()
                    
                    # Key statistics sidebar
                    self._render_sea_level_statistics()
                
                # Two-column layout for correlation and CAI
                with ui.grid(columns=2).classes('w-full gap-6'):
                    # Multi-decadal correlation
                    self._render_multi_decadal_correlation()
                    
                    # Climate Acceleration Index bar chart
                    self._render_cai_bar_chart()
                    self._render_risk_command_panel()
                
                # Scenario simulation and Coastal vulnerability side by side
                with ui.grid(columns=2).classes('w-full gap-6'):
                    # Scenario simulation engine
                    self._render_scenario_simulation_engine()
                    
                    # Coastal Vulnerability Index
                    self._render_coastal_vulnerability_index()
                
                # Additional interactive visualizations
                with ui.grid(columns=3).classes('w-full gap-6'):
                    # Risk Distribution Pie Chart
                    self._render_risk_distribution_pie()
                    
                    # Sea Level Trends by Decade
                    self._render_decadal_trends()
                    
                    # Temperature vs Sea Level Scatter
                    self._render_temp_sealevel_scatter()
                
                # Indian Coastlines Real-Time Monitoring
                self._render_indian_coastlines_monitor()
    
    def _render_enhanced_live_feed(self):
        """Render enhanced live data feed with multiple sources"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20 p-4'):
            with ui.column().classes('gap-3'):
                # Header with export button
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.row().classes('items-center gap-3'):
                        ui.icon('sensors', size='sm').classes('text-green-400')
                        ui.label('LIVE DATA MODE').classes('text-xs font-mono text-green-400 tracking-wider')
                    with ui.row().classes('items-center gap-4'):
                        ui.label('DATA INGESTION STATUS').classes('text-xs text-gray-500 uppercase')
                        # Export button
                        with ui.button(icon='download', on_click=self._show_export_menu).props('flat dense round').classes('text-cyan-400 hover:bg-[#088395]/20'):
                            ui.tooltip('Export Data').classes('bg-[#0D1F2D] text-cyan-400 border border-[#088395]')
                
                # Satellite sources
                with ui.grid(columns=5).classes('w-full gap-4 mt-2'):
                    for source in self.satellite_sources:
                        with ui.row().classes('items-center gap-2'):
                            color_class = f'text-{source["color"]}-500'
                            ui.icon('circle', size='xs').classes(color_class)
                            with ui.column().classes('gap-0'):
                                ui.label(source['name']).classes('text-xs text-gray-300')
                                status_text = f"{source['status']}"
                                if 'time' in source:
                                    status_text += f" {source['time']}"
                                ui.label(status_text).classes(f'text-xs {color_class} font-mono')
                
                # Stats bar
                with ui.row().classes('w-full justify-between mt-3 pt-3 border-t border-[#088395]/10 text-xs text-gray-500'):
                    with ui.row().classes('gap-6'):
                        ui.label('RECORDS INGESTED').classes('text-gray-500')
                        ui.label('16,566').classes('text-cyan-400 font-mono')
                    with ui.row().classes('gap-6'):
                        ui.label('DATA PROCESSED').classes('text-gray-500')
                        ui.label('13.66 GB').classes('text-cyan-400 font-mono')
                    with ui.row().classes('gap-6'):
                        ui.label('ACTIVE STREAMS').classes('text-gray-500')
                        ui.label('5/5').classes('text-green-400 font-mono')
    
    def _render_enhanced_kpi_cards(self):
        """Render enhanced KPI cards with rates"""
        with ui.row().classes('w-full gap-4'):
            # GMSL Rise
            if 'sea_level' in self.datasets and not self.datasets['sea_level'].empty:
                df = self.datasets['sea_level']
                latest = df['sea_level'].iloc[-1]
                rate = (df['sea_level'].iloc[-1] - df['sea_level'].iloc[-13]) / 12 if len(df) > 12 else 0
                self._create_enhanced_kpi_card(
                    'GMSL RISE (SINCE 1993)',
                    f'+{latest:.1f}',
                    'mm',
                    f'▲ +{rate:.1f} mm/yr',
                    'trending_up',
                    'text-cyan-400',
                    rate > 4
                )
            
            # Global Temp Anomaly
            if 'temperature' in self.datasets and not self.datasets['temperature'].empty:
                df = self.datasets['temperature']
                latest = df['temperature_anomaly'].iloc[-1]
                decade_rate = 0.12  # Approximate
                self._create_enhanced_kpi_card(
                    'GLOBAL TEMP ANOMALY',
                    f'+{latest:.2f}',
                    '°C',
                    f'▲ +{decade_rate}°C/decade',
                    'thermostat',
                    'text-red-400',
                    latest > 1.0
                )
            
            # CO2 Concentration
            if 'co2' in self.datasets and not self.datasets['co2'].empty:
                df = self.datasets['co2']
                latest = df['co2_ppm'].iloc[-1]
                rate = (df['co2_ppm'].iloc[-1] - df['co2_ppm'].iloc[-13]) / 12 if len(df) > 12 else 0
                self._create_enhanced_kpi_card(
                    'CO₂ CONCENTRATION',
                    f'{latest:.1f}',
                    'ppm',
                    f'▲ +{rate:.1f} ppm/yr',
                    'co2',
                    'text-orange-400',
                    rate > 2
                )
            
            # Acceleration Index
            if not self.cai_data.empty and 'acceleration' in self.cai_data.columns:
                accel = self.cai_data['acceleration'].iloc[-1] * 1000  # Scale for display
                self._create_enhanced_kpi_card(
                    'ACCELERATION INDEX',
                    f'{abs(accel):.3f}',
                    'mm/yr²',
                    '▲ Accelerating' if accel > 0 else '▼ Decelerating',
                    'speed',
                    'text-yellow-400',
                    abs(accel) > 0.2
                )
    
    def _create_enhanced_kpi_card(self, title, value, unit, rate, icon, icon_color, alert=False):
        """Create enhanced KPI card"""
        border_class = 'border-red-500/50' if alert else 'border-[#088395]/20'
        with ui.card().classes(f'bg-[#0D1F2D]/60 border {border_class} flex-1 min-w-[200px]'):
            with ui.column().classes('p-4 gap-1'):
                with ui.row().classes('w-full items-center justify-between'):
                    ui.label(title).classes('text-xs text-gray-400 uppercase tracking-wide font-mono')
                    ui.icon(icon, size='sm').classes(icon_color)
                
                with ui.row().classes('items-baseline gap-2 mt-2'):
                    ui.label(value).classes('text-3xl font-light text-white')
                    ui.label(unit).classes('text-sm text-gray-400')
                
                rate_color = 'text-orange-400' if alert else 'text-gray-500'
                ui.label(rate).classes(f'text-xs {rate_color} mt-1 font-mono')
    
    def _render_annotated_sea_level_chart(self):
        """Render sea level chart with timeline annotations"""
        if 'sea_level' not in self.datasets or self.datasets['sea_level'].empty:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.row().classes('items-center gap-3'):
                        ui.icon('circle', size='xs').classes('text-green-500')
                        ui.label('Global Mean Sea Level — Satellite Altimetry Record').classes('text-sm font-medium text-gray-300')
                    ui.label('1993-2023 | TOPEX/JASON SERIES').classes('text-xs text-gray-500 font-mono')
                
                df = self.datasets['sea_level']
                
                fig = go.Figure()
                
                # Main sea level trace with gradient fill
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=df['sea_level'],
                    mode='lines',
                    name='Sea Level',
                    line=dict(color='#05BFDB', width=2),
                    fill='tozeroy',
                    fillcolor='rgba(5, 191, 219, 0.2)',
                    hovertemplate='<b>%{x|%Y-%m}</b><br>Level: %{y:.1f} mm<extra></extra>'
                ))
                
                # Add timeline event annotations
                for event in self.timeline_events:
                    event_date = f"{event['year']}-01-01"
                    if event_date in df.index.astype(str):
                        y_pos = df.loc[df.index.year == event['year'], 'sea_level'].iloc[0]
                    else:
                        # Estimate position
                        y_pos = df[df.index.year <= event['year']]['sea_level'].iloc[-1] if len(df[df.index.year <= event['year']]) > 0 else df['sea_level'].min()
                    
                    fig.add_annotation(
                        x=f"{event['year']}-06-01",
                        y=y_pos,
                        text=event['label'],
                        showarrow=True,
                        arrowhead=2,
                        arrowsize=1,
                        arrowwidth=1,
                        arrowcolor=event['color'],
                        ax=0,
                        ay=-40,
                        font=dict(size=9, color=event['color']),
                        bgcolor='rgba(11, 22, 34, 0.8)',
                        bordercolor=event['color'],
                        borderwidth=1
                    )
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=False,
                    margin=dict(l=50, r=20, t=30, b=40),
                    height=550,  # Even bigger!
                    xaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title=''
                    ),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='mm'
                    ),
                    hovermode='x unified',
                    # Add zoom and pan controls
                    dragmode='zoom',
                    modebar=dict(
                        bgcolor='rgba(13, 31, 45, 0.8)',
                        color='#05BFDB',
                        activecolor='#088395'
                    )
                )
                
                ui.plotly(fig).classes('w-full')
                
                # Event legend
                with ui.row().classes('w-full gap-4 mt-2 flex-wrap text-xs'):
                    for event in self.timeline_events[:4]:
                        with ui.row().classes('items-center gap-1'):
                            ui.icon('circle', size='xs').style(f'color: {event["color"]}')
                            ui.label(f"{event['year']} — {event['label']}").classes('text-gray-500')
    def _render_risk_command_panel(self):

        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-cyan-500/20 p-4'):

            ui.label("COASTAL RISK COMMAND").classes(
            "text-sm text-cyan-400 font-medium mb-3"
        )

        # ===== Risk Gauge =====
            risk_score = 67  # replace with dynamic later

            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=risk_score,
                title={'text': "Risk Level"},
                gauge={
                'axis': {'range': [0, 100]},
                'steps': [
                    {'range': [0, 30], 'color': "#10B981"},
                    {'range': [30, 60], 'color': "#F59E0B"},
                    {'range': [60, 100], 'color': "#7F1D1D"}
                ]
            }
        ))

            fig.update_layout(
                height=250,
                paper_bgcolor='#0D1F2D',
                font=dict(color='#9CA3AF')
        )

            ui.plotly(fig).classes("w-full")

        # ===== Alert Feed =====
            ui.separator().classes("my-3")

            alerts = [
            "⚠ Ramanathapuram Risk Rising",
            "📈 GMSL Acceleration Detected",
            "🌡 Temp Anomaly Above 1.2°C"
        ]

            for alert in alerts:
                ui.label(alert).classes("text-xs text-gray-400")

    def _render_sea_level_statistics(self):
        """Render key statistics sidebar for sea level"""
        with ui.column().classes('w-full gap-3'):
            # Current Status Card
            with ui.card().classes('w-full bg-gradient-to-br from-cyan-900/40 to-blue-900/40 border border-cyan-500/30 p-4'):
                with ui.column().classes('gap-2'):
                    ui.label('📊 CURRENT STATUS').classes('text-xs text-cyan-400 font-bold uppercase tracking-wider')
                    
                    if 'sea_level' in self.datasets and not self.datasets['sea_level'].empty:
                        latest = self.datasets['sea_level']['sea_level'].iloc[-1]
                        ui.label(f'+{latest:.1f}mm').classes('text-3xl font-light text-white')
                        ui.label('since 1993 baseline').classes('text-xs text-gray-400')
                    else:
                        ui.label('No data').classes('text-sm text-gray-400')
            
            # Rate Card
            with ui.card().classes('w-full bg-gradient-to-br from-orange-900/40 to-red-900/40 border border-orange-500/30 p-4'):
                with ui.column().classes('gap-2'):
                    ui.label('⚡ CURRENT RATE').classes('text-xs text-orange-400 font-bold uppercase tracking-wider')
                    
                    if 'sea_level' in self.datasets and not self.datasets['sea_level'].empty:
                        df = self.datasets['sea_level']
                        rate = (df['sea_level'].iloc[-1] - df['sea_level'].iloc[-13]) / 12 if len(df) > 12 else 0
                        ui.label(f'+{rate:.2f}').classes('text-3xl font-light text-white')
                        ui.label('mm per year').classes('text-xs text-gray-400')
                    else:
                        ui.label('No data').classes('text-sm text-gray-400')
            
            # Trend Indicator
            with ui.card().classes('w-full bg-gradient-to-br from-purple-900/40 to-pink-900/40 border border-purple-500/30 p-4'):
                with ui.column().classes('gap-2'):
                    ui.label('📈 TREND').classes('text-xs text-purple-400 font-bold uppercase tracking-wider')
                    ui.label('Accelerating').classes('text-2xl font-medium text-white')
                    with ui.row().classes('items-center gap-2 mt-1'):
                        ui.icon('trending_up', size='sm').classes('text-red-400')
                        ui.label('+15% vs 2000s').classes('text-xs text-gray-400')
            
            # Key Events Mini Timeline
            with ui.card().classes('w-full bg-[#0D1F2D]/60 border border-[#088395]/20 p-4'):
                with ui.column().classes('gap-2'):
                    ui.label('🎯 KEY MILESTONES').classes('text-xs text-cyan-400 font-bold uppercase tracking-wider mb-2')
                    
                    milestones = [
                        {'year': '1993', 'label': 'Satellite Era Begins', 'icon': '🛰️'},
                        {'year': '2012', 'label': 'Record Ice Melt', 'icon': '🧊'},
                        {'year': '2020', 'label': '100mm Threshold', 'icon': '📊'},
                        {'year': '2023', 'label': 'Fastest Rate Ever', 'icon': '⚡'},
                        {'year': '2026', 'label': 'Real-Time Monitoring', 'icon': '🌐'}
                    ]
                    
                    for milestone in milestones:
                        with ui.row().classes('items-start gap-2'):
                            ui.label(milestone['icon']).classes('text-lg')
                            with ui.column().classes('gap-0'):
                                ui.label(milestone['year']).classes('text-xs text-cyan-400 font-mono font-bold')
                                ui.label(milestone['label']).classes('text-xs text-gray-400')
    
    def _render_multi_decadal_correlation(self):
        """Render CO2 vs Temperature multi-decadal correlation"""
        if 'co2' not in self.datasets or 'temperature' not in self.datasets:
            return
        
        if self.datasets['co2'].empty or self.datasets['temperature'].empty:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-orange-500')
                        ui.label('CO₂ Concentration vs Temperature Anomaly').classes('text-sm font-medium text-gray-300')
                    ui.label('MULTI-DECADAL CORRELATION').classes('text-xs text-gray-500 font-mono')
                
                # Merge datasets
                co2_df = self.datasets['co2'].copy()
                temp_df = self.datasets['temperature'].copy()
                
                merged = pd.merge(co2_df, temp_df, left_index=True, right_index=True, how='inner')
                
                # Create dual-axis figure
                fig = make_subplots(specs=[[{"secondary_y": True}]])
                
                # Temperature trace
                fig.add_trace(
                    go.Scatter(
                        x=merged.index,
                        y=merged['temperature_anomaly'],
                        mode='lines',
                        name='Temperature',
                        line=dict(color='#EF4444', width=2),
                        hovertemplate='Temp: %{y:.2f}°C<extra></extra>'
                    ),
                    secondary_y=False
                )
                
                # CO2 trace
                fig.add_trace(
                    go.Scatter(
                        x=merged.index,
                        y=merged['co2_ppm'],
                        mode='lines',
                        name='CO₂',
                        line=dict(color='#F59E0B', width=2),
                        hovertemplate='CO₂: %{y:.1f} ppm<extra></extra>'
                    ),
                    secondary_y=True
                )
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=True,
                    legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
                    margin=dict(l=50, r=50, t=30, b=40),
                    height=300,
                    hovermode='x unified',
                    dragmode='zoom',
                    modebar=dict(
                        bgcolor='rgba(13, 31, 45, 0.8)',
                        color='#05BFDB',
                        activecolor='#088395'
                    )
                )
                
                fig.update_xaxes(gridcolor='#1F2937', showgrid=True)
                fig.update_yaxes(title_text="°C", gridcolor='#1F2937', showgrid=True, secondary_y=False)
                fig.update_yaxes(title_text="ppm", gridcolor='#1F2937', showgrid=False, secondary_y=True)
                
                ui.plotly(fig).classes('w-full')
    
    def _render_cai_bar_chart(self):
        """Render Climate Acceleration Index as bar chart"""
        if self.cai_data.empty or 'cai' not in self.cai_data.columns:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-red-500')
                        ui.label('Climate Acceleration Index').classes('text-sm font-medium text-gray-300')
                    ui.label('SECOND-ORDER RATE ANALYSIS').classes('text-xs text-gray-500 font-mono')
                
                # Group by decade and calculate mean CAI
                cai_clean = self.cai_data['cai'].dropna()
                cai_clean.index = pd.to_datetime(cai_clean.index)
                
                # Group by 2-year periods for better visualization
                cai_clean = cai_clean.resample('2YE').mean()
                
                # Take last 10 periods
                cai_plot = cai_clean.tail(10)
                
                # Color by severity
                colors = []
                for val in cai_plot.values:
                    if val > 75:
                        colors.append('#EF4444')  # Critical - Red
                    elif val > 50:
                        colors.append('#F59E0B')  # High - Orange
                    else:
                        colors.append('#10B981')  # Moderate - Green
                
                fig = go.Figure()
                
                fig.add_trace(go.Bar(
                    x=[d.strftime('%Y') for d in cai_plot.index],
                    y=cai_plot.values,
                    marker_color=colors,
                    hovertemplate='<b>%{x}</b><br>CAI: %{y:.1f}<extra></extra>'
                ))
                
                # Add threshold line
                fig.add_hline(y=75, line_dash='dash', line_color='#EF4444', 
                            annotation_text='Critical', annotation_position='right')
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=False,
                    margin=dict(l=50, r=20, t=20, b=40),
                    height=300,
                    xaxis=dict(gridcolor='#1F2937', showgrid=False),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='mm/y²|10⁵',
                        range=[0, 110]
                    ),
                    dragmode='zoom',
                    modebar=dict(
                        bgcolor='rgba(13, 31, 45, 0.8)',
                        color='#05BFDB',
                        activecolor='#088395'
                    )
                )
                
                ui.plotly(fig).classes('w-full')
    
    def _render_risk_distribution_pie(self):
        """Render risk distribution pie chart"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                with ui.row().classes('w-full items-center justify-between'):
                    ui.label('Global Risk Distribution').classes('text-sm font-medium text-gray-300')
                    ui.label('BY REGION').classes('text-xs text-gray-500 font-mono')
                
                # Calculate risk distribution
                risk_counts = {'CRITICAL': 0, 'HIGH': 0, 'MODERATE': 0}
                for region in self.regional_vulnerability:
                    risk_counts[region['risk']] += 1
                
                # Create pie chart
                fig = go.Figure(data=[go.Pie(
                    labels=list(risk_counts.keys()),
                    values=list(risk_counts.values()),
                    hole=0.4,
                    marker=dict(
                        colors=['#EF4444', '#F59E0B', '#FCD34D'],
                        line=dict(color='#0B1622', width=2)
                    ),
                    textinfo='label+percent',
                    textfont=dict(size=11, color='white'),
                    hovertemplate='<b>%{label}</b><br>Count: %{value}<br>%{percent}<extra></extra>'
                )])
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=True,
                    legend=dict(
                        orientation='h',
                        yanchor='bottom',
                        y=-0.2,
                        xanchor='center',
                        x=0.5
                    ),
                    margin=dict(l=20, r=20, t=20, b=60),
                    height=280
                )
                
                ui.plotly(fig).classes('w-full')
    
    def _render_decadal_trends(self):
        """Render sea level trends by decade"""
        if 'sea_level' not in self.datasets or self.datasets['sea_level'].empty:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                with ui.row().classes('w-full items-center justify-between'):
                    ui.label('Decadal Sea Level Trends').classes('text-sm font-medium text-gray-300')
                    ui.label('mm/DECADE').classes('text-xs text-gray-500 font-mono')
                
                df = self.datasets['sea_level']
                df_copy = df.copy()
                df_copy['decade'] = (df_copy.index.year // 10) * 10
                
                # Calculate mean rise per decade
                decadal_data = df_copy.groupby('decade')['sea_level'].agg(['first', 'last']).reset_index()
                decadal_data['rise'] = decadal_data['last'] - decadal_data['first']
                
                # Create bar chart
                fig = go.Figure()
                
                colors = ['#10B981' if rise < 15 else '#F59E0B' if rise < 25 else '#EF4444' 
                         for rise in decadal_data['rise']]
                
                fig.add_trace(go.Bar(
                    x=[f"{int(d)}s" for d in decadal_data['decade']],
                    y=decadal_data['rise'],
                    marker_color=colors,
                    hovertemplate='<b>%{x}</b><br>Rise: %{y:.1f} mm<extra></extra>'
                ))
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=False,
                    margin=dict(l=50, r=20, t=20, b=40),
                    height=280,
                    xaxis=dict(gridcolor='#1F2937', showgrid=False),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Rise (mm)'
                    ),
                    dragmode='zoom',
                    modebar=dict(
                        bgcolor='rgba(13, 31, 45, 0.8)',
                        color='#05BFDB',
                        activecolor='#088395'
                    )
                )
                
                ui.plotly(fig).classes('w-full')
    
    def _render_temp_sealevel_scatter(self):
        """Render temperature vs sea level scatter plot"""
        if 'temperature' not in self.datasets or 'sea_level' not in self.datasets:
            return
        
        if self.datasets['temperature'].empty or self.datasets['sea_level'].empty:
            return
        
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-3'):
                with ui.row().classes('w-full items-center justify-between'):
                    ui.label('Temperature-Sea Level Correlation').classes('text-sm font-medium text-gray-300')
                    ui.label('SCATTER PLOT').classes('text-xs text-gray-500 font-mono')
                
                # Merge datasets
                temp_df = self.datasets['temperature'].copy()
                sl_df = self.datasets['sea_level'].copy()
                merged = pd.merge(temp_df, sl_df, left_index=True, right_index=True, how='inner')
                
                # Sample data for cleaner visualization
                if len(merged) > 500:
                    merged = merged.iloc[::len(merged)//500]
                
                # Color by decade
                merged['decade'] = (merged.index.year // 10) * 10
                
                fig = go.Figure()
                
                for decade in sorted(merged['decade'].unique()):
                    decade_data = merged[merged['decade'] == decade]
                    fig.add_trace(go.Scatter(
                        x=decade_data['temperature_anomaly'],
                        y=decade_data['sea_level'],
                        mode='markers',
                        name=f"{int(decade)}s",
                        marker=dict(size=4, opacity=0.7),
                        hovertemplate='<b>%{text}</b><br>Temp: %{x:.2f}°C<br>Sea Level: %{y:.1f} mm<extra></extra>',
                        text=[d.year for d in decade_data.index]
                    ))
                
                fig.update_layout(
                    plot_bgcolor='#0B1622',
                    paper_bgcolor='#0D1F2D',
                    font=dict(color='#9CA3AF', size=10),
                    showlegend=True,
                    legend=dict(
                        orientation='v',
                        yanchor='top',
                        y=1,
                        xanchor='left',
                        x=1.02,
                        font=dict(size=8)
                    ),
                    margin=dict(l=50, r=80, t=20, b=40),
                    height=280,
                    xaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Temperature Anomaly (°C)'
                    ),
                    yaxis=dict(
                        gridcolor='#1F2937',
                        showgrid=True,
                        title='Sea Level (mm)'
                    ),
                    dragmode='zoom',
                    modebar=dict(
                        bgcolor='rgba(13, 31, 45, 0.8)',
                        color='#05BFDB',
                        activecolor='#088395'
                    )
                )
                
                ui.plotly(fig).classes('w-full')
    
    def _render_indian_coastlines_monitor(self):
        """Render real-time Tamil Nadu coastlines monitoring panel"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-4'):
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.row().classes('items-center gap-3'):
                        ui.icon('public', size='md').classes('text-green-500')
                        ui.label('Tamil Nadu Coastline - Real-Time Monitoring').classes('text-base font-medium text-gray-200')
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-green-500 pulse-glow')
                        ui.label('LIVE').classes('text-xs text-green-400 font-mono uppercase tracking-wider')
                
                ui.label('🌊 Tamil Nadu Coastal Districts - Live Sea Level Data').classes('text-xs text-gray-500 uppercase tracking-wide mb-2')
                
                # Tamil Nadu coastal districts data
                coastal_districts = [
                    {'name': 'Chennai', 'stations': 2, 'level': '+108.7mm', 'trend': 'stable', 'wave': '1.5m', 'icon': '🏙️', 'status': 'normal', 'pop': '7.1M'},
                    {'name': 'Cuddalore', 'stations': 2, 'level': '+112.3mm', 'trend': 'rising', 'wave': '1.8m', 'icon': '🌊', 'status': 'watch', 'pop': '2.6M'},
                    {'name': 'Nagapattinam', 'stations': 3, 'level': '+115.8mm', 'trend': 'rising', 'wave': '2.1m', 'icon': '⚠️', 'status': 'watch', 'pop': '1.6M'},
                    {'name': 'Ramanathapuram', 'stations': 2, 'level': '+118.4mm', 'trend': 'rising', 'wave': '2.3m', 'icon': '🔴', 'status': 'warning', 'pop': '1.4M'},
                    {'name': 'Tuticorin', 'stations': 2, 'level': '+110.1mm', 'trend': 'stable', 'wave': '1.6m', 'icon': '🏖️', 'status': 'normal', 'pop': '1.8M'},
                    {'name': 'Kanyakumari', 'stations': 2, 'level': '+106.5mm', 'trend': 'falling', 'wave': '1.4m', 'icon': '🌴', 'status': 'normal', 'pop': '1.9M'},
                    {'name': 'Thanjavur', 'stations': 1, 'level': '+109.2mm', 'trend': 'stable', 'wave': '1.5m', 'icon': '🏖️', 'status': 'normal', 'pop': '2.4M'},
                    {'name': 'Tiruvarur', 'stations': 1, 'level': '+113.7mm', 'trend': 'rising', 'wave': '1.9m', 'icon': '🌊', 'status': 'watch', 'pop': '1.2M'},
                    {'name': 'Pudukkottai', 'stations': 1, 'level': '+111.4mm', 'trend': 'stable', 'wave': '1.7m', 'icon': '🏖️', 'status': 'normal', 'pop': '1.6M'}
                ]
                
                # Grid of coastal districts
                with ui.grid(columns=3).classes('w-full gap-3'):
                    for district in coastal_districts:
                        status_color = 'border-red-500/40 bg-red-900/10' if district['status'] == 'warning' else 'border-yellow-500/40 bg-yellow-900/10' if district['status'] == 'watch' else 'border-[#088395]/20 bg-[#0B1622]/60'
                        
                        with ui.card().classes(f'w-full border {status_color} p-3 hover:border-cyan-500/40 transition-all'):
                            with ui.column().classes('gap-2'):
                                # Header
                                with ui.row().classes('w-full items-center justify-between'):
                                    with ui.row().classes('items-center gap-2'):
                                        ui.label(district['icon']).classes('text-xl')
                                        ui.label(district['name']).classes('text-sm text-gray-200 font-medium')
                                    
                                    # Trend indicator
                                    trend_icon = '📈' if district['trend'] == 'rising' else '📉' if district['trend'] == 'falling' else '➡️'
                                    ui.label(trend_icon).classes('text-sm')
                                
                                # Data
                                with ui.row().classes('w-full justify-between items-end mt-2'):
                                    with ui.column().classes('gap-0'):
                                        ui.label(district['level']).classes('text-lg text-cyan-400 font-mono font-bold')
                                        ui.label(f"{district['stations']} stations").classes('text-xs text-gray-500')
                                    
                                    with ui.column().classes('items-end gap-0'):
                                        ui.label(f"Wave: {district['wave']}").classes('text-xs text-gray-400')
                                        ui.label(f"Pop: {district['pop']}").classes('text-xs text-gray-500')
                                
                                # Status badge
                                with ui.row().classes('w-full justify-end mt-1'):
                                    status_label = 'WARNING' if district['status'] == 'warning' else 'WATCH' if district['status'] == 'watch' else 'NORMAL'
                                    status_color_text = 'text-red-400 bg-red-900/20' if district['status'] == 'warning' else 'text-yellow-400 bg-yellow-900/20' if district['status'] == 'watch' else 'text-green-400 bg-green-900/20'
                                    ui.label(status_label).classes(f'text-xs {status_color_text} px-2 py-1 rounded font-bold')
                
                # Tamil Nadu summary stats
                with ui.row().classes('w-full gap-3 mt-3'):
                    with ui.card().classes('flex-1 bg-blue-900/20 border border-blue-500/30 p-3'):
                        with ui.column().classes('gap-1'):
                            ui.label('📊 TOTAL DISTRICTS').classes('text-xs text-gray-500 uppercase')
                            ui.label('9').classes('text-2xl text-cyan-400 font-bold')
                    
                    with ui.card().classes('flex-1 bg-blue-900/20 border border-blue-500/30 p-3'):
                        with ui.column().classes('gap-1'):
                            ui.label('📍 MONITORING STATIONS').classes('text-xs text-gray-500 uppercase')
                            ui.label('16').classes('text-2xl text-cyan-400 font-bold')
                    
                    with ui.card().classes('flex-1 bg-blue-900/20 border border-blue-500/30 p-3'):
                        with ui.column().classes('gap-1'):
                            ui.label('👥 POPULATION EXPOSURE').classes('text-xs text-gray-500 uppercase')
                            ui.label('21.6M').classes('text-2xl text-cyan-400 font-bold')
                    
                    with ui.card().classes('flex-1 bg-yellow-900/20 border border-yellow-500/30 p-3'):
                        with ui.column().classes('gap-1'):
                            ui.label('⚠️ ACTIVE ALERTS').classes('text-xs text-gray-500 uppercase')
                            ui.label('4').classes('text-2xl text-yellow-400 font-bold')
                
                # Info banner
                with ui.card().classes('w-full bg-blue-900/20 border border-blue-500/30 p-3 mt-3'):
                    with ui.row().classes('items-start gap-3'):
                        ui.icon('info', size='sm').classes('text-blue-400')
                        with ui.column().classes('gap-1'):
                            ui.label('🔌 Connect Tamil Nadu Marine Data API').classes('text-sm text-blue-300 font-medium')
                            ui.label('Integrate with Tamil Nadu State Disaster Management Authority (TNSDMA), IMD Chennai, or INCOIS for real-time coastal monitoring data.').classes('text-xs text-gray-400 leading-relaxed')
                            with ui.row().classes('gap-2 mt-2'):
                                ui.button('📖 API Guide', on_click=lambda: ui.notify('Check core/realtime_api.py for Tamil Nadu API setup', type='info')).props('flat dense size=sm').classes('text-xs text-blue-400')
                                ui.button('🔄 Refresh Data', on_click=lambda: ui.notify('Refreshing Tamil Nadu coastal data...', type='positive')).props('flat dense size=sm').classes('text-xs text-cyan-400')
    
    def _render_scenario_simulation_engine(self):
        """Render interactive scenario simulation engine"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-4'):
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-orange-500')
                        ui.label('Scenario Simulation Engine').classes('text-sm font-medium text-gray-300')
                    ui.label('PARAMETRIC FORECAST').classes('text-xs text-gray-500 font-mono')
                
                # Sliders container
                with ui.row().classes('w-full gap-8'):
                    # Left: Controls
                    with ui.column().classes('flex-1 gap-4'):
                        # CO2 Growth Rate
                        co2_rate = {'value': 2.5}
                        with ui.column().classes('gap-1'):
                            ui.label('CO₂ GROWTH RATE').classes('text-xs text-gray-400 uppercase')
                            ui.label().bind_text_from(co2_rate, 'value', lambda v: f'{v:.1f}%/yr').classes('text-sm text-cyan-400 font-mono')
                            ui.slider(min=0, max=5, step=0.1, value=2.5, on_change=lambda e: co2_rate.update({'value': e.value})).classes('w-full')
                        
                        # Temperature Sensitivity
                        temp_sens = {'value': 1.5}
                        with ui.column().classes('gap-1'):
                            ui.label('TEMPERATURE SENSITIVITY').classes('text-xs text-gray-400 uppercase')
                            ui.label().bind_text_from(temp_sens, 'value', lambda v: f'{v:.1f}°C/doubling').classes('text-sm text-cyan-400 font-mono')
                            ui.slider(min=1.0, max=3.0, step=0.1, value=1.5, on_change=lambda e: temp_sens.update({'value': e.value})).classes('w-full')
                        
                        # Forecast Horizon
                        horizon = {'value': 30}
                        with ui.column().classes('gap-1'):
                            ui.label('FORECAST HORIZON').classes('text-xs text-gray-400 uppercase')
                            ui.label().bind_text_from(horizon, 'value', lambda v: f'{v} years').classes('text-sm text-cyan-400 font-mono')
                            ui.slider(min=10, max=50, step=5, value=30, on_change=lambda e: horizon.update({'value': int(e.value)})).classes('w-full')
                        
                        ui.button('Run Simulation', icon='play_arrow', on_click=lambda: self._run_scenario_simulation(co2_rate['value'], temp_sens['value'], horizon['value'])).classes('bg-[#088395] text-white mt-2')
                    
                    # Right: Results
                    with ui.column().classes('flex-1 gap-3'):
                        with ui.card().classes('bg-[#0B1622]/80 border border-[#088395]/10 p-3'):
                            ui.label('PROJECTED GMSL BY 2054').classes('text-xs text-gray-500 uppercase mb-2')
                            ui.label('+317 mm').classes('text-3xl text-orange-400 font-light')
                            with ui.row().classes('gap-6 mt-2 text-xs'):
                                with ui.column().classes('gap-1'):
                                    ui.label('UNCERTAINTY RANGE').classes('text-gray-500')
                                    ui.label('242 — 392 mm').classes('text-gray-400 font-mono')
    
    def _render_coastal_vulnerability_index(self):
        """Render Coastal Vulnerability Index with regional scores"""
        with ui.card().classes('w-full bg-[#0D1F2D]/40 border border-[#088395]/20'):
            with ui.column().classes('p-4 gap-4'):
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-red-500')
                        ui.label('Coastal Vulnerability Index').classes('text-sm font-medium text-gray-300')
                    ui.label('RISK INTELLIGENCE').classes('text-xs text-gray-500 font-mono')
                
                # Regional vulnerability bars in 2-column grid
                with ui.grid(columns=2).classes('w-full gap-3'):
                    for region_data in self.regional_vulnerability:
                        with ui.card().classes('bg-[#0B1622]/60 border border-[#088395]/10 p-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                with ui.column().classes('flex-1'):
                                    ui.label(region_data['region']).classes('text-sm text-gray-300 font-medium')
                                    ui.label(f"Pop: {region_data['population']}M").classes('text-xs text-gray-500')
                                
                                with ui.column().classes('items-end'):
                                    risk_color = 'text-red-400' if region_data['risk'] == 'CRITICAL' else 'text-orange-400' if region_data['risk'] == 'HIGH' else 'text-yellow-400'
                                    ui.label(region_data['risk']).classes(f'text-xs {risk_color} font-bold')
                                    ui.label(f"Loss: ${region_data['loss']}B").classes('text-xs text-gray-500')
                            
                            # Risk bar
                            risk_width = 100 if region_data['risk'] == 'CRITICAL' else 75 if region_data['risk'] == 'HIGH' else 50
                            bar_color = 'bg-red-500' if region_data['risk'] == 'CRITICAL' else 'bg-orange-500' if region_data['risk'] == 'HIGH' else 'bg-yellow-500'
                            with ui.row().classes('w-full h-2 bg-gray-800 rounded-full mt-2'):
                                ui.element('div').classes(f'{bar_color} h-full rounded-full').style(f'width: {risk_width}%')
    
    def _run_scenario_simulation(self, co2_rate, temp_sens, horizon):
        """Run scenario simulation"""
        ui.notify(f'Running simulation: CO₂ {co2_rate}%/yr, Temp {temp_sens}°C, {horizon}yr horizon', type='info')
    
    def _show_export_menu(self):
        """Show export menu dialog"""
        with ui.dialog() as export_dialog, ui.card().classes('bg-[#0D1F2D] border border-[#088395]/30 p-6 min-w-[500px]'):
            with ui.column().classes('w-full gap-4'):
                # Header
                with ui.row().classes('w-full items-center justify-between mb-3'):
                    with ui.row().classes('items-center gap-3'):
                        ui.icon('table_chart', size='md').classes('text-cyan-400')
                        ui.label('External Analytics Export').classes('text-lg font-medium text-gray-200')
                    ui.button(icon='close', on_click=export_dialog.close).props('flat dense round size=sm').classes('text-gray-400')
                
                ui.label('POWER BI / CSV').classes('text-xs text-gray-500 font-mono mb-2')
                
                # Export options
                export_options = [
                    {'name': 'GMSL Satellite Altimetry', 'desc': '1993-2023 sea level records with confidence bounds'},
                    {'name': 'CO₂ / Temperature Correlation', 'desc': 'Multi-decadal CO₂ and temperature anomaly series'},
                    {'name': 'Acceleration Index', 'desc': 'Second-order rate of sea level change'},
                    {'name': 'Coastal Vulnerability Index', 'desc': 'Regional risk scoring with population exposure'}
                ]
                
                with ui.column().classes('w-full gap-2'):
                    for option in export_options:
                        with ui.card().classes('bg-[#0B1622]/60 border border-[#088395]/10 p-3 hover:border-[#088395]/40 cursor-pointer'):
                            ui.label(option['name']).classes('text-sm text-gray-300 font-medium')
                            ui.label(option['desc']).classes('text-xs text-gray-500 mt-1')
                
                # Export buttons
                with ui.row().classes('w-full gap-3 mt-4'):
                    ui.button('Export CSV', icon='description', on_click=lambda: self._export_all_csv(export_dialog)).props('outline').classes('flex-1 border-[#088395] text-[#05BFDB]')
                    ui.button('Export for Power BI', icon='download', on_click=lambda: self._export_powerbi(export_dialog)).classes('flex-1 bg-[#088395] text-white')
        
        export_dialog.open()
    
    def _export_all_csv(self, dialog=None):
        """Export all datasets as CSV"""
        ui.notify('Exporting all datasets to CSV...', type='positive')
        if dialog:
            dialog.close()
    
    def _export_powerbi(self, dialog=None):
        """Export for Power BI"""
        ui.notify('Preparing Power BI export package...', type='positive')
        if dialog:
            dialog.close()
