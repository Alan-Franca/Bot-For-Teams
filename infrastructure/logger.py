import logging
import os

def _get_log_path() -> str:
    """Returns the log file path inside %APPDATA%\\TeamsBotAutomator\\."""
    app_data = os.environ.get("APPDATA", os.path.expanduser("~"))
    app_dir = os.path.join(app_data, "TeamsBotAutomator")
    os.makedirs(app_dir, exist_ok=True)
    return os.path.join(app_dir, "bot_footprint.log")

class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        self.logger = logging.getLogger("TeamsBotLogger")
        self.logger.setLevel(logging.DEBUG)
        
        # Prevent adding handlers multiple times
        if not self.logger.handlers:
            handler = logging.FileHandler(_get_log_path(), encoding="utf-8")
            formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            
            # Also log to console (will show in debug builds only)
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)

    def footprint(self, step_name: str, details: str = ""):
        """Logs a footprint for easy debugging of steps."""
        msg = f"[FOOTPRINT] -> {step_name}"
        if details:
            msg += f" | {details}"
        self.logger.debug(msg)

    def info(self, msg: str):
        self.logger.info(msg)

    def error(self, msg: str):
        self.logger.error(msg)
    
    def warning(self, msg: str):
        self.logger.warning(msg)

# Global instance
logger = Logger()
