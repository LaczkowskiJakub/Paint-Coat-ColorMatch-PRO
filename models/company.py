from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from database.connection import Base

class CompanyInfo(Base):
    __tablename__ = 'company_info'
    
    id = Column(Integer, primary_key=True, index=True)
    section = Column(String(50), nullable=False)
    title = Column(String(200))
    content = Column(Text)
    order_num = Column(Integer, default=0)
    icon = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)
