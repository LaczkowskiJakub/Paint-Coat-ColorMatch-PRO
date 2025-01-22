from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from database.connection import Base

class Project(Base):
    __tablename__ = 'projects'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    image_emoji = Column(String(10))
    colors_used = Column(String(200))
    category = Column(String(50))
    featured = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
