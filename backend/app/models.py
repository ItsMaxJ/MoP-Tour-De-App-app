from sqlalchemy import String, JSON, ForeignKey, Enum as SQLEnum, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .extensions import db

from enum import Enum as PyEnum

class Direction(PyEnum):
    OUTBOUND = "outbound"
    INBOUND = "inbound"

class Product(db.Model):
    __tablename__: str = "product"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    cost: Mapped[int] = mapped_column(nullable=False)

    def to_dict(self) -> dict[str, object]:
        return {"id": self.id, "name": self.name, "cost": self.cost}

class Journey(db.Model):
    __tablename__: str = "journey"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    line_id: Mapped[int] = mapped_column(ForeignKey("line.id", ondelete="CASCADE"), nullable=False)
    direction: Mapped[Direction] = mapped_column(SQLEnum(Direction), nullable=False)
    
    line: Mapped["Line"] = relationship(back_populates="journeys")
    
    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "line_id": self.line_id,
            "direction": self.direction.value
        }

class Route(db.Model):
    __tablename__: str = "route"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    line_id: Mapped[int] = mapped_column(ForeignKey("line.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    
    line: Mapped["Line"] = relationship(back_populates="routes")
    route_stops: Mapped[list["RouteStop"]] = relationship(
        back_populates="route",
        order_by="RouteStop.position",
        cascade="all, delete-orphan"
    )
    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "name": self.name,
            "stops": [rs.to_dict() for rs in self.route_stops]
        }

class RouteStop(db.Model):
    __tablename__: str = "route_stop"
    
    route_id: Mapped[int] = mapped_column(ForeignKey("route.id", ondelete="CASCADE"), primary_key=True)
    stop_id: Mapped[int] = mapped_column(ForeignKey("stop.id", ondelete="CASCADE"), primary_key=True)
    position: Mapped[int] = mapped_column(nullable=False)
    
    route: Mapped["Route"] = relationship(back_populates="route_stops")
    stop: Mapped["Stop"] = relationship()
    
    __table_args__ = (
        UniqueConstraint("route_id", "position", name="uq_route_position"),
    )
    
    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.stop.id,
            "name": self.stop.name,
            "position": self.position,
            "x": self.stop.x,
            "y": self.stop.y
        }

class Line(db.Model):
    __tablename__: str = "line"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    number: Mapped[str] = mapped_column(String(20), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[str] = mapped_column(String(255), nullable=False)
    color: Mapped[str] = mapped_column(String(255), nullable=False)
    
    journeys: Mapped[list["Journey"]] = relationship(back_populates="line", cascade="all, delete-orphan")
    routes: Mapped[list["Route"]] = relationship(back_populates="line", cascade="all, delete-orphan")
    
    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "number": self.number,
            "name": self.name,
            "type": self.type,
            "color": self.color
        }
    
    def to_detail_dict(self) -> dict[str, object]:
        return {
            **self.to_dict(),
            "routes": [r.to_dict() for r in self.routes],
            "journeys": [j.to_dict() for j in self.journeys]
        }

class Stop(db.Model):
    __tablename__: str = "stop"
    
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
    
    route_stops: Mapped[list["RouteStop"]] = relationship(back_populates="stop")
    
    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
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
