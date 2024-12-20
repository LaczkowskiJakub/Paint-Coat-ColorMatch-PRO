from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from datetime import datetime
from database.connection import Base

class Product(Base):
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    category = Column(String(50), nullable=False)
    price_min = Column(Float, nullable=False)
    price_max = Column(Float, nullable=False)
    description = Column(Text)
    features = Column(Text)
    image_emoji = Column(String(10))
    stock_status = Column(String(20), default='in_stock')
    rating = Column(Float, default=5.0)
    reviews_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'price_range': f"{self.price_min}-{self.price_max} zł",
            'description': self.description,
            'features': self.features,
            'image_emoji': self.image_emoji,
            'rating': self.rating,
            'reviews_count': self.reviews_count
        }
