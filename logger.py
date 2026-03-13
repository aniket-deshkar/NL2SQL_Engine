import json
import os
from datetime import datetime
from typing import Dict, Any
from config import LOG_FILE

class Logger:
    @staticmethod
    def log(entry: Dict[str, Any]):
        entry["timestamp"] = datetime.now().isoformat()
        logs = []
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, 'r') as f:
                try:
                    logs = json.load(f)
                except json.JSONDecodeError:
                    logs = []
        logs.append(entry)
        with open(LOG_FILE, 'w') as f:
            json.dump(logs, f, indent=4)