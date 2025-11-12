"""
Production monitoring and health checks
"""
from fastapi import HTTPException
from pathlib import Path
from typing import Dict
import psutil
import os

def get_system_health() -> Dict:
    """Get comprehensive system health metrics"""
    try:
        # CPU and Memory
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        return {
            "system": {
                "cpu_percent": round(cpu_percent, 2),
                "memory_percent": round(memory.percent, 2),
                "memory_available_mb": round(memory.available / 1024 / 1024, 2),
                "disk_percent": round(disk.percent, 2),
                "disk_free_gb": round(disk.free / 1024 / 1024 / 1024, 2)
            },
            "status": "healthy" if cpu_percent < 90 and memory.percent < 90 else "warning"
        }
    except ImportError:
        # psutil not available, return basic info
        return {
            "system": {
                "status": "monitoring_unavailable",
                "message": "Install psutil for detailed system metrics"
            },
            "status": "healthy"
        }
    except Exception as e:
        return {
            "system": {
                "status": "error",
                "error": str(e)
            },
            "status": "error"
        }

def check_dependencies() -> Dict:
    """Check all system dependencies"""
    checks = {
        "model_files": False,
        "data_directory": False,
        "python_version": False
    }
    
    # Check model files
    model_dir = Path("./models/latest")
    checks["model_files"] = (
        (model_dir / "model.bin").exists() and 
        (model_dir / "schema.json").exists()
    )
    
    # Check data directory
    data_dir = Path("./data/processed")
    checks["data_directory"] = data_dir.exists()
    
    # Check Python version
    import sys
    checks["python_version"] = sys.version_info >= (3, 9)
    checks["python_version_str"] = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    
    all_healthy = all(checks.values())
    
    return {
        "dependencies": checks,
        "status": "healthy" if all_healthy else "degraded"
    }

