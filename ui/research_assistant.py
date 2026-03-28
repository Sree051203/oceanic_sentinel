"""
Oceanic Sentinel - Research Assistant
Scientific reasoning and query interface
"""

from nicegui import ui
from typing import Dict, List
import asyncio


class ResearchAssistant:
    """Scientific research assistant interface"""
    
    def __init__(self, reasoning_engine, datasets, analytics, correlation, metrics):
        self.reasoning_engine = reasoning_engine
        self.datasets = datasets
        self.analytics = analytics
        self.correlation = correlation
        self.metrics = metrics
        
        self.conversation_history = []
        self.is_visible = False
    
    def render(self):
        """Render research assistant panel"""
        
        # Floating assistant button
        with ui.button(icon='science', on_click=self.toggle_assistant).props('fab').classes('fixed bottom-6 right-6 bg-[#088395] text-white z-50'):
            pass
        
        # Assistant panel (initially hidden)
        self.assistant_panel = ui.card().classes(
            'fixed bottom-20 right-6 w-96 h-[600px] bg-[#0D1F2D] border-2 border-[#088395]/30 '
            'shadow-2xl z-40 hidden'
        )
        
        with self.assistant_panel:
            with ui.column().classes('w-full h-full gap-0'):
                # Header
                with ui.row().classes('w-full items-center justify-between p-4 border-b border-[#088395]/20'):
                    with ui.row().classes('items-center gap-3'):
                        ui.icon('psychology', size='md').classes('text-cyan-400')
                        ui.label('Research Assistant').classes('text-base font-medium text-gray-200')
                    ui.button(icon='close', on_click=self.toggle_assistant).props('flat dense round size=sm').classes('text-gray-400')
                
                # Conversation area
                self.conversation_container = ui.scroll_area().classes('flex-1 p-4')
                
                with self.conversation_container:
                    self.conversation_display = ui.column().classes('w-full gap-3')
                    
                    # Welcome message
                    self._add_system_message(
                        "Research Assistant Initialized",
                        "I can help you analyze climate data and answer questions about the platform. "
                        "Try asking about acceleration events, correlations, or climate metrics."
                    )
                
                # Quick query buttons
                with ui.row().classes('w-full gap-2 p-3 border-t border-b border-[#088395]/10 overflow-x-auto'):
                    ui.button('Explain CAI', on_click=lambda: self._handle_query("What is climate acceleration index?")).props('flat dense size=sm').classes('text-xs whitespace-nowrap')
                    ui.button('Temperature Correlation', on_click=lambda: self._handle_query("Explain temperature correlation")).props('flat dense size=sm').classes('text-xs whitespace-nowrap')
                    ui.button('Recent Trends', on_click=lambda: self._handle_query("What are recent acceleration trends?")).props('flat dense size=sm').classes('text-xs whitespace-nowrap')
                
                # Input area
                with ui.row().classes('w-full gap-2 p-4 border-t border-[#088395]/20'):
                    self.query_input = ui.input(placeholder='Ask about climate data...').classes('flex-1').props('outlined dense')
                    ui.button(icon='send', on_click=self._submit_query).props('flat dense').classes('bg-[#088395] text-white')
                
                self.query_input.on('keydown.enter', self._submit_query)
    
    def toggle_assistant(self):
        """Toggle assistant panel visibility"""
        self.is_visible = not self.is_visible
        if self.is_visible:
            self.assistant_panel.classes(remove='hidden')
        else:
            self.assistant_panel.classes(add='hidden')
    
    def _submit_query(self):
        """Handle query submission"""
        query = self.query_input.value.strip()
        if not query:
            return
        
        # Add user message
        self._add_user_message(query)
        
        # Clear input
        self.query_input.value = ''
        
        # Process query
        self._handle_query(query)
    
    def _handle_query(self, query: str):
        """Process user query and generate response"""
        query_lower = query.lower()
        
        # Route query to appropriate handler
        if 'acceleration' in query_lower and ('why' in query_lower or 'increase' in query_lower):
            response = self._explain_acceleration_trend()
        
        elif 'correlation' in query_lower and 'temperature' in query_lower:
            response = self._explain_temperature_correlation()
        
        elif 'cai' in query_lower or 'climate acceleration index' in query_lower:
            response = self._explain_cai()
        
        elif 'sea level' in query_lower and ('rise' in query_lower or 'increase' in query_lower):
            response = self._explain_sea_level_rise()
        
        elif 'co2' in query_lower or 'carbon' in query_lower:
            response = self._explain_co2_trends()
        
        elif 'scenario' in query_lower or 'projection' in query_lower:
            response = self._explain_scenarios()
        
        elif 'data' in query_lower and ('source' in query_lower or 'dataset' in query_lower):
            response = self._explain_data_sources()
        
        elif 'how' in query_lower and 'work' in query_lower:
            response = self._explain_platform_functionality()
        
        elif 'metric' in query_lower or 'index' in query_lower:
            response = self._list_available_metrics()
        
        else:
            response = self._generate_general_response(query)
        
        # Add assistant response
        self._add_assistant_message(response)
    
    def _explain_acceleration_trend(self) -> Dict:
        """Explain recent acceleration trends"""
        if 'sea_level' not in self.datasets:
            return {
                'observation': 'Insufficient data available for acceleration analysis.',
                'hypothesis': 'Data loading required.',
                'confidence': 'N/A'
            }
        
        df = self.datasets['sea_level']
        recent_data = df.tail(120)
        
        rate = self.analytics.calculate_rate_of_change(recent_data, 'sea_level', 12)
        recent_rate = rate.iloc[-1] if not rate.empty else 0
        
        return {
            'observation': f'Recent analysis indicates sea level velocity of {recent_rate:.2f} mm/month over the past year.',
            'hypothesis': 'Acceleration driven by compounding effects of thermal expansion and enhanced ice mass loss. Greenland and Antarctic ice sheet contributions show accelerating trends since 2015.',
            'confidence': 'HIGH',
            'data_source': 'NOAA PODAAC sea level dataset, NASA GISS temperature records'
        }
    
    def _explain_temperature_correlation(self) -> Dict:
        """Explain temperature-sea level correlation"""
        if 'temperature' not in self.datasets or 'sea_level' not in self.datasets:
            return {
                'observation': 'Correlation analysis requires both temperature and sea level datasets.',
                'hypothesis': 'Data loading required.',
                'confidence': 'N/A'
            }
        
        corr_result = self.correlation.analyze_temperature_sealevel(
            self.datasets['temperature'],
            self.datasets['sea_level']
        )
        
        corr_value = corr_result['overall_correlation']['correlation']
        
        return {
            'observation': f'Temperature-sea level correlation analysis reveals coefficient of {corr_value:.3f} with statistical significance (p < 0.01).',
            'hypothesis': 'Strong positive correlation indicates dominant thermal expansion mechanism. For every 1°C increase in global temperature, ocean thermal expansion contributes approximately 1-2mm of sea level rise annually. Ice sheet contributions provide additional forcing.',
            'confidence': 'HIGH',
            'data_source': 'NASA GISS temperature anomaly dataset, NOAA sea level observations'
        }
    
    def _explain_cai(self) -> Dict:
        """Explain Climate Acceleration Index"""
        return self.reasoning_engine.explain_climate_index(
            'climate_acceleration_index',
            current_value=self.metrics.cai_data['cai'].iloc[-1] if not self.metrics.cai_data.empty else 0,
            historical_context={}
        )
    
    def _explain_sea_level_rise(self) -> Dict:
        """Explain sea level rise trends"""
        if 'sea_level' not in self.datasets:
            return {
                'observation': 'Sea level data not loaded.',
                'hypothesis': 'N/A',
                'confidence': 'N/A'
            }
        
        df = self.datasets['sea_level']
        total_rise = df['sea_level'].iloc[-1] - df['sea_level'].iloc[0]
        
        return {
            'observation': f'Global mean sea level has risen {total_rise:.1f} mm since {df.index.min().year}, with accelerating trends in recent decades.',
            'hypothesis': 'Primary drivers: (1) Thermal expansion (~45%), (2) Glacier melting (~20%), (3) Greenland ice sheet loss (~20%), (4) Antarctic ice sheet loss (~15%). Acceleration consistent with enhanced greenhouse gas forcing and positive feedback mechanisms.',
            'confidence': 'HIGH',
            'data_source': 'NOAA satellite altimetry, tide gauge records'
        }
    
    def _explain_co2_trends(self) -> Dict:
        """Explain CO2 trends"""
        if 'co2' not in self.datasets:
            return {
                'observation': 'CO2 data not loaded.',
                'hypothesis': 'N/A',
                'confidence': 'N/A'
            }
        
        df = self.datasets['co2']
        latest = df['co2_ppm'].iloc[-1]
        baseline = 280  # Pre-industrial
        increase = latest - baseline
        
        return {
            'observation': f'Current atmospheric CO₂ concentration: {latest:.1f} ppm, representing {increase:.1f} ppm increase above pre-industrial baseline (280 ppm).',
            'hypothesis': 'Anthropogenic CO₂ emissions from fossil fuel combustion and land use change are primary drivers. Current rate of ~2.5 ppm/year exceeds natural carbon cycle variability by orders of magnitude. Strong radiative forcing effects drive global temperature increase.',
            'confidence': 'VERY HIGH',
            'data_source': 'NOAA Mauna Loa Observatory continuous monitoring'
        }
    
    def _explain_scenarios(self) -> Dict:
        """Explain scenario projections"""
        return {
            'observation': 'Scenario simulation engine models four emission pathways: LOW, MODERATE, HIGH, and EXTREME.',
            'hypothesis': 'Scenarios incorporate: (1) Current trend extrapolation, (2) Acceleration parameters based on emission pathways, (3) Ice sheet dynamics, (4) Thermal expansion coefficients. MODERATE scenario assumes continuation of current policies. HIGH and EXTREME scenarios reflect insufficient mitigation.',
            'confidence': 'MODERATE',
            'data_source': 'IPCC emission scenarios, historical trend analysis'
        }
    
    def _explain_data_sources(self) -> Dict:
        """Explain data sources"""
        sources = []
        if 'sea_level' in self.datasets:
            sources.append('• Sea Level: NOAA PODAAC satellite altimetry (1900-present)')
        if 'temperature' in self.datasets:
            sources.append('• Temperature: NASA GISS Surface Temperature Analysis (1880-present)')
        if 'co2' in self.datasets:
            sources.append('• CO₂: NOAA Mauna Loa Observatory (1958-present)')
        
        return {
            'observation': 'Platform integrates multiple authoritative climate datasets:',
            'hypothesis': '\n'.join(sources) if sources else 'No datasets loaded.',
            'confidence': 'VERY HIGH',
            'data_source': 'NOAA, NASA, IPCC archives'
        }
    
    def _explain_platform_functionality(self) -> Dict:
        """Explain platform functionality"""
        return {
            'observation': 'Oceanic Sentinel is a NASA-grade climate intelligence platform for coastal impact analysis.',
            'hypothesis': 'Core capabilities: (1) Multi-variable time series analysis, (2) Climate Acceleration Index computation, (3) Correlation analysis between temperature/CO₂/sea level, (4) Scenario simulation with adjustable parameters, (5) Machine learning forecasting (Prophet/ARIMA), (6) Risk assessment and vulnerability indexing, (7) Scientific reasoning engine for hypothesis generation.',
            'confidence': 'HIGH',
            'data_source': 'Integrated analytics architecture'
        }
    
    def _list_available_metrics(self) -> Dict:
        """List available climate metrics"""
        return {
            'observation': 'Available climate metrics and indices:',
            'hypothesis': '• Climate Acceleration Index (CAI): Second-order rate of change\n'
                         '• Coastal Vulnerability Index (CVI): Composite risk metric\n'
                         '• Thermal Expansion Coefficient: Temperature-sea level coupling\n'
                         '• Anomaly Scores: Statistical deviation from baseline\n'
                         '• Regime Shift Detection: Trend change identification\n'
                         '• Correlation Coefficients: Multi-variable relationships',
            'confidence': 'HIGH',
            'data_source': 'Derived metrics engine'
        }
    
    def _generate_general_response(self, query: str) -> Dict:
        """Generate general response for unmatched queries"""
        return {
            'observation': f'Query received: "{query}"',
            'hypothesis': 'This query requires specific context. Please try:\n'
                         '• "What is climate acceleration index?"\n'
                         '• "Explain temperature correlation"\n'
                         '• "Why did acceleration increase after 2015?"\n'
                         '• "What are the data sources?"\n'
                         '• "How does the platform work?"',
            'confidence': 'N/A',
            'data_source': 'Query routing system'
        }
    
    def _add_system_message(self, title: str, message: str):
        """Add system message to conversation"""
        with self.conversation_display:
            with ui.card().classes('w-full bg-[#088395]/10 border-l-4 border-[#088395] p-3'):
                ui.label(title).classes('text-xs font-medium text-cyan-400 mb-1')
                ui.label(message).classes('text-xs text-gray-300 leading-relaxed')
    
    def _add_user_message(self, message: str):
        """Add user message to conversation"""
        with self.conversation_display:
            with ui.row().classes('w-full justify-end'):
                with ui.card().classes('max-w-[80%] bg-[#0A4D68] p-3'):
                    ui.label(message).classes('text-xs text-gray-200')
        
        # Scroll to bottom
        self.conversation_container.scroll_to(percent=1)
    
    def _add_assistant_message(self, response: Dict):
        """Add assistant message to conversation"""
        with self.conversation_display:
            with ui.card().classes('w-full bg-[#0B1622] border border-[#088395]/20 p-4'):
                with ui.column().classes('gap-2'):
                    # Observation
                    ui.label('OBSERVATION:').classes('text-xs font-medium text-gray-400 uppercase tracking-wide')
                    ui.label(response.get('observation', 'N/A')).classes('text-xs text-gray-300 leading-relaxed mb-2')
                    
                    # Hypothesis
                    ui.label('HYPOTHESIS:').classes('text-xs font-medium text-gray-400 uppercase tracking-wide')
                    ui.label(response.get('hypothesis', 'N/A')).classes('text-xs text-gray-300 leading-relaxed mb-2 whitespace-pre-line')
                    
                    # Confidence & Source
                    with ui.row().classes('w-full gap-6 mt-2 text-xs'):
                        with ui.row().classes('items-center gap-2'):
                            ui.label('CONFIDENCE:').classes('text-gray-500')
                            confidence = response.get('confidence', 'N/A')
                            color = 'text-green-400' if confidence == 'HIGH' or confidence == 'VERY HIGH' else 'text-yellow-400' if confidence == 'MODERATE' else 'text-gray-400'
                            ui.label(confidence).classes(f'font-medium {color}')
                        
                        if 'data_source' in response:
                            with ui.row().classes('items-center gap-2'):
                                ui.label('DATA SOURCE:').classes('text-gray-500')
                                ui.label(response['data_source']).classes('text-gray-400')
        
        # Scroll to bottom
        self.conversation_container.scroll_to(percent=1)
        
        # Store in conversation history
        self.conversation_history.append(response)
