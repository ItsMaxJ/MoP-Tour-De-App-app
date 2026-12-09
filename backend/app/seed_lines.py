import csv
from pathlib import Path

from .models import Line
from .extensions import db

def seedLines():
		csv_path = Path(__file__).resolve().parents[1] / "data" / "lines.csv"
		with csv_path.open(newline="", encoding="utf-8") as csvfile:
				rows = csv.DictReader(csvfile)
				valid_columns = {c.name for c in Line.__table__.columns}
				lines = [
						Line(**{k: v for k, v in row.items() if k in valid_columns})
						for row in rows
				]

		db.session.execute(db.delete(Line))
		db.session.add_all(lines)
		db.session.commit()
