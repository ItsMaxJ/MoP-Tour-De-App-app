import csv
from pathlib import Path
from sqlalchemy import Boolean, Float, Integer, ARRAY, JSON

from .models import Stop
from .extensions import db

def auto_cast_row(model, row: dict) -> dict:
    parsed = {}
    columns = model.__table__.columns
    
    for key, value in row.items():
        if key not in columns:
            continue
            
        col_type = columns[key].type
        
        if isinstance(col_type, Boolean):
            parsed[key] = value.lower() == "true"
        elif isinstance(col_type, Float):
            parsed[key] = float(value) if value else None
        elif isinstance(col_type, Integer):
            parsed[key] = int(value) if value else None
        elif isinstance(col_type, (ARRAY, JSON)):
            parsed[key] = value.split(";") if value else []
        else:
            parsed[key] = value
            
    return parsed

def seedStops():
    csv_path = Path(__file__).resolve().parents[1] / "data" / "stops.csv"
    with csv_path.open(newline="", encoding="utf-8") as csvfile:
        rows = csv.DictReader(csvfile)
        stops = [Stop(**auto_cast_row(Stop, row)) for row in rows]

    db.session.execute(db.delete(Stop))
    db.session.add_all(stops)
    db.session.commit()
