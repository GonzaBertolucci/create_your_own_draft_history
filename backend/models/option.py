from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Text
from app.database import Base
#from typing import List, Optional
#from sqlalchemy import Column, ForeignKey, String, Float, Integer, Boolean, Text
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.node import Node

class Option(Base):
  __tablename__ = "Option"
  id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  node_id: Mapped[int] = mapped_column(ForeignKey("Node.id"))
  text: Mapped[str] = mapped_column(Text)
  requires_potential: Mapped[int | None] = mapped_column()
  effects_overall: Mapped[int | None] = mapped_column()
  next_node_id: Mapped[int] = mapped_column(ForeignKey("Node.id"))
  node: Mapped["Node"] = relationship(back_populates="options", foreign_keys="Option.node_id")
  