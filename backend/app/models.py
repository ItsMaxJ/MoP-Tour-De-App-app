from sqlalchemy import String, JSON
from sqlalchemy.orm import Mapped, mapped_column

from .extensions import db


class Product(db.Model):
	__tablename__: str = "product"

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	name: Mapped[str] = mapped_column(String(100), nullable=False)
	cost: Mapped[int] = mapped_column(nullable=False)

	def to_dict(self) -> dict[str, object]:
		return {"id": self.id, "name": self.name, "cost": self.cost}

class Line(db.Model):
	__tablename__: str = "line"

	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	number: Mapped[str] = mapped_column(String(20), nullable=False)
	name: Mapped[str] = mapped_column(String(255), nullable=False)
	type: Mapped[str] = mapped_column(String(255), nullable=False)
	color: Mapped[str] = mapped_column(String(255), nullable=False)
	routes: Mapped[list[dict]] = mapped_column(JSON, nullable=False, default=list)
	
	def to_dict(self) -> dict[str, object]:
		return {"id": self.id,
						"number": self.number,
						"name": self.name,
						"type": self.type,
						"color": self.color,
						}
	def to_detail_dict(self) -> dict[str, object]:
		return {**self.to_dict(), "routes": self.routes}
		
class Stop(db.Model):
	__tablename__: str = "stops"
	
	id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
	name: Mapped[str] = mapped_column(String(255), nullable=False)
	lines: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
	is_transfer: Mapped[bool] = mapped_column()
	transfer_lines: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
	x: Mapped[float] = mapped_column()
	y: Mapped[float] = mapped_column()
	wheelchair_accessible: Mapped[bool] = mapped_column()
	has_shelter: Mapped[bool] = mapped_column()
	has_bench: Mapped[bool] = mapped_column()
	has_ticket_machine: Mapped[bool] = mapped_column()
	has_display: Mapped[bool] = mapped_column()
	image_url: Mapped[str] = mapped_column(String(255), nullable=True)
	
	def to_dict(self) -> dict[str, object]:
		return {"id": self.id,
				"name": self.name,
				"lines": self.lines,
				"is_transfer": self.is_transfer,
				"transfer_lines": self.transfer_lines,
				"x": self.x,
				"y": self.y,
				"wheelchair_accessible":  self.wheelchair_accessible,
				"has_shelter": self.has_shelter,
				"has_bench": self.has_bench,
				"has_ticket_machine": self.has_ticket_machine,
				"has_display": self.has_display,
				"image_url": self.image_url,
				}
