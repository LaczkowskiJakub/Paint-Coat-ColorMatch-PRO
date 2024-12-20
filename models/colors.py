from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from database.connection import Base

class Color(Base):
    __tablename__ = 'colors'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(20), unique=True, nullable=False)
    hex_code = Column(String(7), nullable=False)
    rgb_r = Column(Integer, nullable=False)
    rgb_g = Column(Integer, nullable=False)
    rgb_b = Column(Integer, nullable=False)
    category = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)
    description = Column(String(500))
    popularity = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Color(name='{self.name}', code='{self.code}')>"
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'code': self.code,
            'hex': self.hex_code,
            'rgb': [self.rgb_r, self.rgb_g, self.rgb_b],
            'category': self.category,
            'price': self.price,
            'description': self.description
        }
