from datetime import datetime

from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Integer, DateTime, Text
from app.core.database import Base

class Note(Base):
    
    __tablename__ = 'notes'
        
    id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title : Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=True)
    
    created_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now())
    updated_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now(), onupdate=datetime.now())
    