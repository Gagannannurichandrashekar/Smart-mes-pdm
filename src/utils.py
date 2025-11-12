from pathlib import Path
from typing import Union
import json
from datetime import datetime

def save_json(obj, path: Union[str, Path]):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w") as f:
        json.dump(obj, f, indent=2)

def load_json(path: Union[str, Path]):
    p = Path(path)
    if not p.exists():
        return {}
    with open(p, "r") as f:
        return json.load(f)

def get_risk_level(score: float) -> tuple:
    """Determine risk level and recommendation based on failure score"""
    if score < 0.1:
        return ("LOW", "Normal operation. Continue routine monitoring.", 1)
    elif score < 0.3:
        return ("MODERATE", "Monitor closely. Schedule routine inspection within 30 days.", 2)
    elif score < 0.7:
        return ("HIGH", "Schedule maintenance within 7 days. Review equipment logs.", 3)
    else:
        return ("CRITICAL", "Immediate action required! Schedule maintenance within 24 hours.", 4)

def format_timestamp(ts) -> str:
    """Format timestamp to ISO string"""
    if isinstance(ts, str):
        return ts
    if hasattr(ts, 'isoformat'):
        return ts.isoformat()
    return str(ts)
