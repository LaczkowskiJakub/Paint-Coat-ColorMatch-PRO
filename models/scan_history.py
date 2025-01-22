from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from datetime import datetime
from database.connection import Base

class ScanHistory(Base):
    __tablename__ = 'scan_history'
    
    id = Column(Integer, primary_key=True, index=True)
    detected_hex = Column(String(7), nullable=False)
    detected_rgb_r = Column(Integer, nullable=False)
    detected_rgb_g = Column(Integer, nullable=False)
    detected_rgb_b = Column(Integer, nullable=False)
    matched_color_id = Column(Integer, ForeignKey('colors.id'))
    accuracy = Column(Float)
    session_id = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
