from database.connection import SessionLocal
from models.colors import Color
import math

def find_closest_colors(target_rgb, limit=5, category=None):
    db = SessionLocal()
    try:
        query = db.query(Color)
        if category:
            query = query.filter(Color.category == category)
        
        colors = query.all()
        results = []
        
        for color in colors:
            color_rgb = (color.rgb_r, color.rgb_g, color.rgb_b)
            distance = color_distance_euclidean(target_rgb, color_rgb)
            accuracy = max(0, 100 - (distance / 4.41))
            
            results.append({
                'color': color.to_dict(),
                'distance': distance,
                'accuracy': round(accuracy, 2)
            })
        
        results.sort(key=lambda x: x['distance'])
        return results[:limit]
    finally:
        db.close()

def color_distance_euclidean(rgb1, rgb2):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(rgb1, rgb2)))
