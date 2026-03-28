"""
Oceanic Sentinel - Enhanced Main Application
NASA-Grade Climate Intelligence Platform with Advanced Features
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

# Import core modules
try:
    from core.data_loader import DataLoader
    from core.analytics_engine import AnalyticsEngine
    from core.correlation_engine import CorrelationEngine
    from core.derived_metrics import DerivedMetrics
    from core.scenario_simulator import ScenarioSimulator
    from core.research_reasoning_engine import ResearchReasoningEngine
except ImportError as e:
    logger.error(f"Failed to import core modules: {e}")
    print(f"\n❌ ERROR: Cannot import core modules: {e}")
    sys.exit(1)

# Try to import ML forecast (optional)
try:
    from core.ml_forecast import MLForecast
    ML_AVAILABLE = True
except ImportError:
    logger.warning("ML Forecast module not available")
    ML_AVAILABLE = False
    MLForecast = None

# Import UI modules - use enhanced dashboard
try:
    from ui.dashboard_enhanced import EnhancedDashboard
    from ui.research_assistant import ResearchAssistant
except ImportError as e:
    logger.error(f"Failed to import UI modules: {e}")
    print(f"\n❌ ERROR: Cannot import UI modules: {e}")
    sys.exit(1)


class OceanicSentinelEnhanced:
    """Enhanced application controller with advanced features"""
    
    def __init__(self):
        self.data_dir = Path(os.getenv('DATA_DIR', './data'))
        self.app_name = "Coastal Climate Impact Analytics"
        self.version = "v2.4"
        
        # Check data directory
        if not self.data_dir.exists():
            logger.error(f"Data directory not found: {self.data_dir}")
            print(f"\n❌ ERROR: Data directory not found: {self.data_dir}")
            sys.exit(1)
        
        # Initialize core systems
        logger.info("Initializing Oceanic Sentinel Enhanced...")
        print(f"\n🌊 Initializing {self.app_name} {self.version}...")
        
        try:
            self.data_loader = DataLoader(str(self.data_dir))
            self.analytics_engine = AnalyticsEngine()
            self.correlation_engine = CorrelationEngine()
            self.derived_metrics = DerivedMetrics()
            self.scenario_simulator = ScenarioSimulator()
            
            if ML_AVAILABLE:
                self.ml_forecast = MLForecast()
            else:
                self.ml_forecast = None
            
            self.reasoning_engine = ResearchReasoningEngine()
            
        except Exception as e:
            logger.error(f"Failed to initialize: {e}")
            print(f"\n❌ ERROR: {e}")
            sys.exit(1)
        
        # Load datasets
        logger.info("Loading climate datasets...")
        print("📊 Loading climate datasets...")
        
        try:
            self.datasets = self.data_loader.load_all_datasets()
            
            for name, df in self.datasets.items():
                if not df.empty:
                    print(f"   ✓ {name}: {len(df)} records")
                else:
                    print(f"   ⚠ {name}: No data")
            
        except Exception as e:
            logger.error(f"Failed to load datasets: {e}")
            self.datasets = {}
        
        self.dashboard = None
        self.research_assistant = None
    
    def run(self):
        """Launch the enhanced application"""
        # Configure NiceGUI with custom theme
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
        
        # Initialize enhanced dashboard
        try:
            self.dashboard = EnhancedDashboard(
                datasets=self.datasets,
                analytics=self.analytics_engine,
                correlation=self.correlation_engine,
                metrics=self.derived_metrics,
                simulator=self.scenario_simulator,
                ml_forecast=self.ml_forecast,
                data_dir=self.data_dir
            )
        except Exception as e:
            logger.error(f"Dashboard initialization failed: {e}")
            print(f"\n❌ ERROR: {e}")
            sys.exit(1)
        
        # Initialize research assistant
        try:
            self.research_assistant = ResearchAssistant(
                reasoning_engine=self.reasoning_engine,
                datasets=self.datasets,
                analytics=self.analytics_engine,
                correlation=self.correlation_engine,
                metrics=self.derived_metrics
            )
        except Exception as e:
            logger.warning(f"Research assistant init failed: {e}")
            self.research_assistant = None
        
        # Build interface
        self._build_interface()
        
        # Start server
        port = int(os.getenv('PORT', 8080))
        logger.info(f"Starting {self.app_name} {self.version} on port {port}")
        print(f"\n🚀 Starting server on port {port}...")
        print(f"📱 Open browser to: http://localhost:{port}")
        print(f"🎨 Enhanced NASA-grade interface with advanced features!")
        print("\nPress CTRL+C to stop\n")
        
        try:
            ui.run(
                port=port,
                title=f"{self.app_name} - Sea Level Prediction System {self.version}",
                dark=True,
                reload=False,
                show=False
            )
        except Exception as e:
            logger.error(f"Server failed: {e}")
            print(f"\n❌ ERROR: {e}")
            sys.exit(1)
    
    def _build_interface(self):
        """Build enhanced user interface"""
        # Custom header with branding
        with ui.header().classes('bg-[#0B1622] border-b border-[#088395]/30'):
            with ui.row().classes('w-full items-center justify-between px-6 py-2'):
                with ui.row().classes('items-center gap-4'):
                    # Logo
                    logo_path = self.data_dir / os.getenv('LOGO_FILE', 'WhatsApp_Image_2025-06-07_at_1_29_02_PM-removebg-preview.png')
                    if logo_path.exists():
                        ui.image(str(logo_path)).classes('h-10 opacity-70')
                    
                    with ui.column().classes('gap-0'):
                        ui.label(self.app_name).classes('text-xl font-light text-[#05BFDB] tracking-wide')
                        ui.label(f'Sea Level Prediction System {self.version}').classes('text-xs text-gray-500 font-light')
                
                # System status
                with ui.row().classes('items-center gap-6 text-xs text-gray-400'):
                    ui.icon('circle', size='xs').classes('text-green-500 pulse-glow')
                    ui.label('LIVE DATA FEED').classes('text-green-400 font-mono')
                    ui.label().bind_text_from(self.dashboard, 'utc_time').classes('font-mono')
        
        # Main content
        self.dashboard.render()
        
        # Research assistant
        if self.research_assistant:
            self.research_assistant.render()


def main():
    """Application entry point"""
    print("="*70)
    print("  COASTAL CLIMATE IMPACT ANALYTICS")
    print("  Sea Level Prediction System v2.4")
    print("  NASA-Grade Climate Intelligence Platform")
    print("="*70)
    
    try:
        app_instance = OceanicSentinelEnhanced()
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
