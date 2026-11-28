import csv
from pathlib import Path

from .models import Line
from .extensions import db

def seedLines():
	csv_path = Path(__file__).resolve().parents[1] / "data" / "lines.csv"
	with csv_path.open(newline="", encoding="utf-8") as csvfile:
		rows = csv.DictReader(csvfile)
		lines = []
		for row in rows:
			lines.append(
				Line(
					name = row["name"],
					type = row["type"],
					color = row["color"],
				)
			)
	db.session.execute(db.delete(Line))
	db.session.add_all(lines)
	db.session.commit()

