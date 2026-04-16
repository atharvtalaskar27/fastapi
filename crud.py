from sqlalchemy.orm import Session
from app.models import Product

def create_product(db: Session, product):
    db_product = Product(
        category=product.category,
        gender=product.gender,  # 🔥 FIRST
        name=product.name,
        brand=product.brand,
        price=product.price,
        color=product.color,
        image_url=product.image_url,

        skin_types=",".join(product.skin_types),
        skin_tones=",".join(product.skin_tones),
        face_shapes=",".join(product.face_shapes),

        outfit_group=product.outfit_group,

        description=product.description
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
def get_products(db):
    return db.query(Product).all()