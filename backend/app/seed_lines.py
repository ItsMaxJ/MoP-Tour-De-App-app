import csv
from pathlib import Path

from .models import Line
from .extensions import db

def seedLines(hardId_to_db_id):
	csv_path = Path(__file__).resolve().parents[1] / "data" / "lines.csv"
	with csv_path.open(newline="", encoding="utf-8") as csvfile:
		rows = list(csv.DictReader(csvfile))
	valid_columns = {c.name for c in Line.__table__.columns}
	
	lines_data = []
	for row in rows:
		routes_str = row.pop("routes", "")
		
		if routes_str:
			csv_hardIds = [int(x) for x in routes_str.split(";")]
			row["routes"] = [{"id": hardId_to_db_id[hid], "direction": "forward"} for hid in csv_hardIds if hid in hardId_to_db_id]
		else:
			row["routes"] = []
		
		filtered_row = {k: v for k, v in row.items() if k in valid_columns}
		lines_data.append(filtered_row)
	
	db.session.execute(db.delete(Line))
	db.session.add_all([Line(**d) for d in lines_data])
	db.session.commit()
