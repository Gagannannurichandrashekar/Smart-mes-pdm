"""
Enhanced validation for industry-ready API
"""
from fastapi import HTTPException
from typing import List, Dict
import pandas as pd
from datetime import datetime

def validate_prediction_request(rows: List[Dict]) -> None:
    """Validate prediction request data"""
    if not rows:
        raise HTTPException(status_code=400, detail="No equipment data provided")
    
    if len(rows) > 1000:
        raise HTTPException(
            status_code=400, 
            detail="Maximum 1000 equipment per request. Use batch endpoint for larger datasets."
        )
    
    required_fields = ["equipment_id", "timestamp", "runtime_hrs", "temp_c", 
                      "vibration_rms", "pressure_bar", "current_a"]
    
    for idx, row in enumerate(rows):
        # Check required fields
        missing = [field for field in required_fields if field not in row]
        if missing:
            raise HTTPException(
                status_code=400,
                detail=f"Row {idx}: Missing required fields: {', '.join(missing)}"
            )
        
        # Validate data types and ranges
        try:
            # Validate numeric ranges
            if not (-50 <= row.get("temp_c", 0) <= 250):
                raise HTTPException(
                    status_code=400,
                    detail=f"Row {idx}: Temperature out of valid range (-50 to 250°C)"
                )
            
            if not (0 <= row.get("pressure_bar", 0) <= 500):
                raise HTTPException(
                    status_code=400,
                    detail=f"Row {idx}: Pressure out of valid range (0 to 500 bar)"
                )
            
            if not (0 <= row.get("current_a", 0) <= 400):
                raise HTTPException(
                    status_code=400,
                    detail=f"Row {idx}: Current out of valid range (0 to 400A)"
                )
            
            if not (0 <= row.get("vibration_rms", 0) <= 150):
                raise HTTPException(
                    status_code=400,
                    detail=f"Row {idx}: Vibration out of valid range (0 to 150 RMS)"
                )
            
            if row.get("runtime_hrs", 0) < 0:
                raise HTTPException(
                    status_code=400,
                    detail=f"Row {idx}: Runtime hours cannot be negative"
                )
            
            # Validate timestamp
            try:
                datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
            except:
                raise HTTPException(
                    status_code=400,
                    detail=f"Row {idx}: Invalid timestamp format. Use ISO 8601 format."
                )
            
            # Validate equipment ID
            if not row["equipment_id"] or len(row["equipment_id"]) > 100:
                raise HTTPException(
                    status_code=400,
                    detail=f"Row {idx}: Invalid equipment_id (must be 1-100 characters)"
                )
                
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=400,
                detail=f"Row {idx}: Validation error - {str(e)}"
            )

