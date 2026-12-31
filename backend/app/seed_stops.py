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
        rows = list(csv.DictReader(csvfile))
    
    stops_to_create = []
    hardIds = []
    for row in rows:
        hardIds.append(int(row.pop("hardId")))
        stops_to_create.append(Stop(**auto_cast_row(Stop, row)))
    
    db.session.execute(db.delete(Stop))
    db.session.add_all(stops_to_create)
    db.session.flush()
    
    hardId_to_db_id = dict(zip(hardIds, [s.id for s in stops_to_create]))
    db_id_to_name = {s.id: s.name for s in stops_to_create}
    
    db.session.commit()
    return hardId_to_db_id, db_id_to_name