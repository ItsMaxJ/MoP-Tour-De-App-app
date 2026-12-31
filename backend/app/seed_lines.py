import csv
from pathlib import Path

from .models import Line, Journey, Direction, Route, RouteStop
from .extensions import db

def seedLines(hardId_to_db_id, db_id_to_name):
    csv_path = Path(__file__).resolve().parents[1] / "data" / "lines.csv"
    with csv_path.open(newline="", encoding="utf-8") as csvfile:
        rows = list(csv.DictReader(csvfile))
    
    valid_columns = {c.name for c in Line.__table__.columns}
    
    lines_data = []
    routes_data = []
    
    for row in rows:
        routes_str = row.pop("routes", "")
        
        if routes_str:
            csv_hardIds = [int(x) for x in routes_str.split(";")]
            stop_ids = [hardId_to_db_id[hid] for hid in csv_hardIds if hid in hardId_to_db_id]
            
            first_id = stop_ids[0]
            last_id = stop_ids[-1]
            first_name = db_id_to_name[first_id]
            last_name = db_id_to_name[last_id]
            
            routes_data.append((row["name"], last_name, stop_ids))
            routes_data.append((row["name"], first_name, list(reversed(stop_ids))))
        
        filtered_row = {k: v for k, v in row.items() if k in valid_columns}
        lines_data.append(filtered_row)
    
    db.session.execute(db.delete(RouteStop))
    db.session.execute(db.delete(Route))
    db.session.execute(db.delete(Journey))
    db.session.execute(db.delete(Line))
    db.session.flush()
    
    lines = [Line(**d) for d in lines_data]
    db.session.add_all(lines)
    db.session.flush()
    
    line_name_to_id = {line.name: line.id for line in lines}
    
    for line_name, direction_name, stop_ids in routes_data:
        line_id = line_name_to_id[line_name]
        
        route = Route(line_id=line_id, name=direction_name)
        db.session.add(route)
        db.session.flush()
        
        for position, stop_id in enumerate(stop_ids, 1):
            rs = RouteStop(route_id=route.id, stop_id=stop_id, position=position)
            db.session.add(rs)
    
    journeys = []
    for line in lines:
        for direction in Direction:
            journeys.append(Journey(line_id=line.id, direction=direction))
    
    db.session.add_all(journeys)
    db.session.commit()
