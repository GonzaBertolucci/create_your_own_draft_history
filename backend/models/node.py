from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Text
#from typing import List, Optional
#from sqlalchemy import Column, ForeignKey, String, Float, Integer, Boolean, Text
from app.database import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.option import Option

class Node(Base):
  __tablename__ = "Node"
  id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
  text: Mapped[str] = mapped_column(Text)
  is_ending: Mapped[bool] = mapped_column(nullable=False)
  ending_type: Mapped[str] = mapped_column(Text)
  options: Mapped[List["Option"]] = relationship(back_populates="node", foreign_keys="Option.node_id")
  
  
  