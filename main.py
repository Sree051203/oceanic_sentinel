"""
Oceanic Sentinel - Main Application
NASA-Grade Climate Intelligence Platform
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from nicegui import ui, app
import logging

# Load environment
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import core modules
from core.data_loader import DataLoader
from core.analytics_engine import AnalyticsEngine
from core.correlation_engine import CorrelationEngine
from core.derived_metrics import DerivedMetrics
from core.scenario_simulator import ScenarioSimulator
from core.ml_forecast import MLForecast
from core.research_reasoning_engine import ResearchReasoningEngine

# Import UI modules
from ui.dashboard_enhanced import EnhancedDashboard as Dashboard
from ui.research_assistant import ResearchAssistant


class OceanicSentinel:
    """Main application controller"""
    
    def __init__(self):
        self.data_dir = Path(os.getenv('DATA_DIR', './data'))
        self.app_name = os.getenv('APP_NAME', 'Oceanic Sentinel')
        self.version = os.getenv('APP_VERSION', '1.0.0')
        
        # Initialize core systems
        logger.info("Initializing Oceanic Sentinel...")
        self.data_loader = DataLoader(str(self.data_dir))
        self.analytics_engine = AnalyticsEngine()
        self.correlation_engine = CorrelationEngine()
        self.derived_metrics = DerivedMetrics()
        self.scenario_simulator = ScenarioSimulator()
        self.ml_forecast = MLForecast()
        self.reasoning_engine = ResearchReasoningEngine()
        
        # Load datasets
        logger.info("Loading climate datasets...")
        self.datasets = self.data_loader.load_all_datasets()
        
        # Initialize UI
        self.dashboard = None
        self.research_assistant = None
    
    def run(self):
        """Launch the application"""
        # Configure NiceGUI
        ui.colors(
            primary='#0A4D68',
            secondary='#088395', 
            accent='#05BFDB',
            dark='#0B1622',
            positive='#00D9FF',
            negative='#FF6B6B',
            info='#088395',
            warning='#FFA500'
        )
        
        # Initialize dashboard
        self.dashboard = Dashboard(
            datasets=self.datasets,
            analytics=self.analytics_engine,
            correlation=self.correlation_engine,
            metrics=self.derived_metrics,
            simulator=self.scenario_simulator,
            ml_forecast=self.ml_forecast,
            data_dir=self.data_dir
        )
        
        # Initialize research assistant
        self.research_assistant = ResearchAssistant(
            reasoning_engine=self.reasoning_engine,
            datasets=self.datasets,
            analytics=self.analytics_engine,
            correlation=self.correlation_engine,
            metrics=self.derived_metrics
        )
        
        # Build interface
        self._build_interface()
        
        # Start server
        port = int(os.getenv('PORT', 8080))
        logger.info(f"Starting {self.app_name} v{self.version} on port {port}")
        
        ui.run(
            port=port,
            title=self.app_name,
            dark=True,
            reload=os.getenv('AUTO_RELOAD', 'false').lower() == 'true',
            show=False
        )
    
    def _build_interface(self):
        """Build main user interface"""
        with ui.header().classes('bg-[#0B1622] border-b border-[#088395]/30'):
            with ui.row().classes('w-full items-center justify-between px-6 py-2'):
                with ui.row().classes('items-center gap-4'):
                    # Logo
                    logo_path = self.data_dir / os.getenv('LOGO_FILE', 'WhatsApp_Image_2025-06-07_at_1_29_02_PM-removebg-preview.png')
                    if logo_path.exists():
                        ui.image(str(logo_path)).classes('h-10 opacity-70')
                    
                    with ui.column().classes('gap-0'):
                        ui.label('Coastal Climate Impact Analytics').classes('text-xl font-light text-[#05BFDB] tracking-wide')
                        ui.label('Sea Level Prediction System v2.4').classes('text-xs text-gray-500 font-light')
                
                # System status
                with ui.row().classes('items-center gap-6 text-xs text-gray-400'):
                    ui.icon('circle', size='xs').classes('text-green-500')
                    ui.label('LIVE DATA FEED').classes('text-green-400 font-mono')
                    ui.label().bind_text_from(self.dashboard, 'utc_time').classes('font-mono')
        
        # Main content
        self.dashboard.render()
        
        # Research assistant panel
        if self.research_assistant:
            self.research_assistant.render()


def main():
    """Application entry point"""
    app_instance = OceanicSentinel()
    app_instance.run()


if __name__ in {"__main__", "__mp_main__"}:
    main()
