from sqlalchemy import Column, Integer, String, Text
from app.db import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    # 🔥 CATEGORY FIRST
    category = Column(String)   # shirt / pant / skincare / goggles
    gender = Column(String)   # male / female / unisex
    # BASIC INFO
    name = Column(String)
    brand = Column(String)

    # PRODUCT DETAILS
    price = Column(Integer)
    color = Column(String)

    # IMAGE
    image_url = Column(String)

    # 🔥 LABELS
    skin_types = Column(String)     # oily,dry,normal
    skin_tones = Column(String)     # fair,medium,dark
    face_shapes = Column(String)    # round,oval,square

    # 🔥 COMBO
    outfit_group = Column(String)

    # EXTRA
    description = Column(Text)