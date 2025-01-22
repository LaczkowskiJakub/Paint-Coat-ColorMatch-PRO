from sqlalchemy import Column, Integer, String, Text, Float, DateTime, Boolean
from datetime import datetime
from database.connection import Base

class Review(Base):
    __tablename__ = 'reviews'
    
    id = Column(Integer, primary_key=True, index=True)
    author_name = Column(String(100), nullable=False)
    author_role = Column(String(100))
    rating = Column(Float, nullable=False)
    text = Column(Text, nullable=False)
    avatar_emoji = Column(String(10))
    is_featured = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
