from datetime import datetime, timezone
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String
#from typing import List, Optional
#from sqlalchemy import Column, ForeignKey, String, Float, Integer, Boolean, Text
from app.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.node import Node


class Story(Base):
  __tablename__ = "Story"
  id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  overall: Mapped[int] = mapped_column(nullable=False)
  draft_pick: Mapped[int] = mapped_column(nullable=False)
  potential: Mapped[int] = mapped_column(nullable=False)
  team: Mapped[str] = mapped_column(String(50))
  created_at: Mapped[datetime] = mapped_column(default = lambda: (datetime.now(timezone.utc)), nullable=False)
  title: Mapped[str] = mapped_column(nullable=False)
  current_node_id: Mapped[int] = mapped_column(ForeignKey("Node.id"))
  
  current_node: Mapped["Node"] = relationship()
  