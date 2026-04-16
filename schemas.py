from pydantic import BaseModel
from typing import List

class ProductCreate(BaseModel):
    id:int
    category: str   # 🔥 FIRST
    gender: str
    name: str
    brand: str

    price: int
    color: str

    image_url: str

    skin_types: List[str]
    skin_tones: List[str]
    face_shapes: List[str]

    outfit_group: str

    description: str