"""
Oceanic Sentinel - Main Application (Windows Compatible)
NASA-Grade Climate Intelligence Platform
"""

import os
import sys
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

# Check for missing dependencies
MISSING_DEPS = []

try:
    import pandas
    import numpy
    import plotly
except ImportError as e:
    MISSING_DEPS.append(str(e))
    logger.error(f"Missing critical dependency: {e}")
    print("\n❌ ERROR: Missing required packages!")
    print("Please install: pip install pandas numpy plotly nicegui python-dotenv openpyxl xlrd scipy")
    sys.exit(1)

# Import core modules
try:
    from core.data_loader import DataLoader
    from core.analytics_engine import AnalyticsEngine
    from core.correlation_engine import CorrelationEngine
    from core.derived_metrics import DerivedMetrics
    from core.scenario_simulator import ScenarioSimulator
except ImportError as e:
    logger.error(f"Failed to import core modules: {e}")
    print("\n❌ ERROR: Cannot import core modules!")
    print("Make sure you're running from the oceanic_sentinel folder")
    print("Current directory:", os.getcwd())
    sys.exit(1)

# Try to import ML forecast (optional)
try:
    from core.ml_forecast import MLForecast
    ML_AVAILABLE = True
except ImportError:
    logger.warning("ML Forecast module not available (Prophet/ARIMA missing)")
    ML_AVAILABLE = False
    MLForecast = None

# Try to import reasoning engine (optional)
try:
    from core.research_reasoning_engine import ResearchReasoningEngine
    REASONING_AVAILABLE = True
except ImportError:
    logger.warning("Reasoning engine not available")
    REASONING_AVAILABLE = False
    ResearchReasoningEngine = None

# Import UI modules
try:
    from ui.dashboard import Dashboard
    from ui.research_assistant import ResearchAssistant
except ImportError as e:
    logger.error(f"Failed to import UI modules: {e}")
    print("\n❌ ERROR: Cannot import UI modules!")
    sys.exit(1)


class OceanicSentinel:
    """Main application controller"""
    
    def __init__(self):
        self.data_dir = Path(os.getenv('DATA_DIR', './data'))
        self.app_name = os.getenv('APP_NAME', 'Oceanic Sentinel')
        self.version = os.getenv('APP_VERSION', '1.0.0')
        
        # Check if data directory exists
        if not self.data_dir.exists():
            logger.error(f"Data directory not found: {self.data_dir}")
            print(f"\n❌ ERROR: Data directory not found: {self.data_dir}")
            print("Please ensure the 'data' folder exists with climate datasets")
            sys.exit(1)
        
        # Initialize core systems
        logger.info("Initializing Oceanic Sentinel...")
        print(f"\n🌊 Initializing {self.app_name} v{self.version}...")
        
        try:
            self.data_loader = DataLoader(str(self.data_dir))
            self.analytics_engine = AnalyticsEngine()
            self.correlation_engine = CorrelationEngine()
            self.derived_metrics = DerivedMetrics()
            self.scenario_simulator = ScenarioSimulator()
            
            if ML_AVAILABLE:
                self.ml_forecast = MLForecast()
                logger.info("ML Forecast module loaded")
            else:
                self.ml_forecast = None
                logger.warning("ML Forecast disabled (missing dependencies)")
            
            if REASONING_AVAILABLE:
                self.reasoning_engine = ResearchReasoningEngine()
                logger.info("Reasoning engine loaded")
            else:
                self.reasoning_engine = None
                logger.warning("Reasoning engine disabled")
            
        except Exception as e:
            logger.error(f"Failed to initialize core systems: {e}")
            print(f"\n❌ ERROR during initialization: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)
        
        # Load datasets
        logger.info("Loading climate datasets...")
        print("📊 Loading climate datasets...")
        
        try:
            self.datasets = self.data_loader.load_all_datasets()
            
            # Print dataset summary
            for name, df in self.datasets.items():
                if not df.empty:
                    print(f"   ✓ {name}: {len(df)} records")
                else:
                    print(f"   ⚠ {name}: No data loaded")
            
        except Exception as e:
            logger.error(f"Failed to load datasets: {e}")
            print(f"\n⚠ WARNING: Some datasets failed to load: {e}")
            self.datasets = {}
        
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
        try:
            self.dashboard = Dashboard(
                datasets=self.datasets,
                analytics=self.analytics_engine,
                correlation=self.correlation_engine,
                metrics=self.derived_metrics,
                simulator=self.scenario_simulator,
                ml_forecast=self.ml_forecast,
                data_dir=self.data_dir
            )
        except Exception as e:
            logger.error(f"Failed to initialize dashboard: {e}")
            print(f"\n❌ ERROR: Dashboard initialization failed: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)
        
        # Initialize research assistant
        if REASONING_AVAILABLE and self.reasoning_engine:
            try:
                self.research_assistant = ResearchAssistant(
                    reasoning_engine=self.reasoning_engine,
                    datasets=self.datasets,
                    analytics=self.analytics_engine,
                    correlation=self.correlation_engine,
                    metrics=self.derived_metrics
                )
            except Exception as e:
                logger.warning(f"Research assistant initialization failed: {e}")
                self.research_assistant = None
        
        # Build interface
        self._build_interface()
        
        # Start server
        port = int(os.getenv('PORT', 8080))
        logger.info(f"Starting {self.app_name} v{self.version} on port {port}")
        print(f"\n🚀 Starting server on port {port}...")
        print(f"📱 Open browser to: http://localhost:{port}")
        print("\nPress CTRL+C to stop\n")
        
        try:
            ui.run(
                port=port,
                title=self.app_name,
                dark=True,
                reload=os.getenv('AUTO_RELOAD', 'false').lower() == 'true',
                show=False
            )
        except Exception as e:
            logger.error(f"Failed to start server: {e}")
            print(f"\n❌ ERROR: Server failed to start: {e}")
            if "Address already in use" in str(e):
                print(f"Port {port} is already in use. Try changing PORT in .env file")
            sys.exit(1)
    
    def _build_interface(self):
        """Build main user interface"""
        with ui.header().classes('bg-[#0B1622] border-b border-[#088395]/30'):
            with ui.row().classes('w-full items-center justify-between px-6 py-2'):
                with ui.row().classes('items-center gap-4'):
                    # Logo
                    logo_path = self.data_dir / os.getenv('LOGO_FILE', 'WhatsApp_Image_2025-06-07_at_1_29_02_PM-removebg-preview.png')
                    if logo_path.exists():
                        ui.image(str(logo_path)).classes('h-10 opacity-80')
                    
                    ui.label(self.app_name).classes('text-2xl font-light text-[#05BFDB] tracking-wider')
                    ui.label('Climate Intelligence Platform').classes('text-sm text-gray-400 font-light')
                
                # System status
                with ui.row().classes('items-center gap-6 text-xs text-gray-400'):
                    ui.label().bind_text_from(self.dashboard, 'utc_time').classes('font-mono')
                    ui.label('|').classes('text-gray-600')
                    with ui.row().classes('items-center gap-2'):
                        ui.icon('circle', size='xs').classes('text-green-500')
                        ui.label('SYSTEM ACTIVE')
        
        # Main content
        self.dashboard.render()
        
        # Research assistant panel
        if self.research_assistant:
            self.research_assistant.render()


def main():
    """Application entry point"""
    print("="*60)
    print("  OCEANIC SENTINEL - Climate Intelligence Platform")
    print("  NASA-Grade Coastal Climate Impact Analytics")
    print("="*60)
    
    try:
        app_instance = OceanicSentinel()
        app_instance.run()
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down gracefully...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ FATAL ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ in {"__main__", "__mp_main__"}:
    main()
