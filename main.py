from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db import engine, Base, SessionLocal
from app import models, schemas, crud

from fastapi.staticfiles import StaticFiles

app = FastAPI()

# ✅ Create DB
Base.metadata.create_all(bind=engine)

# ✅ Static images
app.mount("/static", StaticFiles(directory="static"), name="static")

# ✅ DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ Home route
@app.get("/")
def home():
    return {"message": "API is running"}

# ✅ Add product
@app.post("/add-product")
def add_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product)

# ✅ Get all products
@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    products = crud.get_products(db)
    return products

# 🔥 FINAL RECOMMEND API
@app.post("/recommend")
def recommend(user: dict, db: Session = Depends(get_db)):

    products = db.query(models.Product).all()

    shirts = []
    pants = []
    skincare = []
    goggles = []

    selected_group = None

    # Step 1: find shirt based on skin tone
    for p in products:
        if p.category == "shirt" and user["skin_tone"] in (p.skin_tones or ""):
            shirts.append(p)
            selected_group = p.outfit_group
            break   # take only one shirt

    # Step 2: find pant using outfit_group
    for p in products:
        if p.category == "pant" and p.outfit_group == selected_group:
            pants.append(p)
            break

    # Step 3: skincare (skin type)
    for p in products:
        if p.category == "skincare" and user["skin_type"] in (p.skin_types or ""):
            skincare.append(p)
            break

    # Step 4: goggles (face shape)
    for p in products:
        if p.category == "goggles" and user["face_shape"] in (p.face_shapes or ""):
            goggles.append(p)
            break

    return {
        "shirt": shirts,
        "pant": pants,
        "skincare": skincare,
        "goggles": goggles
    }
@app.delete("/delete-product/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()

    if not product:
        return {"error": "Product not found"}

    db.delete(product)
    db.commit()
    return {"message": f"Product {product_id} deleted"}
@app.put("/update-product/{product_id}")
def update_product(product_id: int, product: schemas.ProductCreate, db: Session = Depends(get_db)):

    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()

    if not db_product:
        return {"error": "Product not found"}

    # 🔥 Update fields
    db_product.category = product.category
    db_product.gender = product.gender
    db_product.name = product.name
    db_product.brand = product.brand
    db_product.price = product.price
    db_product.color = product.color
    db_product.image_url = product.image_url

    db_product.skin_types = ",".join(product.skin_types)
    db_product.skin_tones = ",".join(product.skin_tones)
    db_product.face_shapes = ",".join(product.face_shapes)

    db_product.outfit_group = product.outfit_group
    db_product.description = product.description

    db.commit()
    db.refresh(db_product)

    return db_product