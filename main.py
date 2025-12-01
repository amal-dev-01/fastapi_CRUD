from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List


from database import SessionLocal, engine
import models
import schemas

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency: Create DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



# # Create Product
# @app.post("/products/", response_model=schemas.Product)
# def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
#     new_product = models.Product(**product.dict())
#     db.add(new_product)
#     db.commit()
#     db.refresh(new_product)
#     return new_product



# # Read all products
# @app.get("/products/", response_model=list[schemas.Product])
# def get_products(db: Session = Depends(get_db)):
#     return db.query(models.Product).all()



# # Read one
# @app.get("/products/{id}", response_model=schemas.Product)
# def get_product(id: int, db: Session = Depends(get_db)):
#     product = db.query(models.Product).filter(models.Product.id == id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
#     return product


# # Update product
# @app.put("/products/{id}", response_model=schemas.Product)
# def update_product(id: int, updated: schemas.ProductCreate, db: Session = Depends(get_db)):
#     product = db.query(models.Product).filter(models.Product.id == id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
#     product.name = updated.name
#     product.price = updated.price
#     db.commit()
#     return product


# @app.delete("/products/{id}", response_model=schemas.Product)
# def delete_product(id: int, db: Session =  Depends(get_db)):
#     product =  db.query(models.Product).filter(models.Product.id == id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
#     db.delete(product)
#     db.commit()
#     return {"message": "Product deleted"}



@app.post("/categories/", response_model=schemas.Category)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    new_category = models.Category(**category.dict())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category



@app.get("/categories/", response_model=list[schemas.Category])
def get_categorys(db: Session = Depends(get_db)):
    return db.query(models.Category).all()


@app.get("/categories/{id}", response_model=schemas.Category)
def get_category(id: int, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@app.put("/categories/{id}/", response_model=schemas.Category)
def update_category(id: int, category_data: schemas.CategoryCreate, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == id).first()
    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    category.name = category_data.name
    db.commit()
    db.refresh(category)
    return category


@app.delete("/categories/{id}", response_model=schemas.Category)
def delete_category(id: int, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    db.delete(category)
    db.commit()
    return category


@app.post("/products/", response_model=schemas.Product)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    new_product = models.Product(**product.dict())
    category_exists = db.query(models.Category).filter(models.Category.id == product.category_id).first()
    if not category_exists:
        raise HTTPException(status_code=400, detail="Category does not exist")

    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


@app.get("/products/", response_model=List[schemas.Product])
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()


@app.get("/products/{product_id}", response_model=schemas.Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.delete("/products/{id}", response_model=schemas.Product)
def delete_product(id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return product



@app.get("/categories/{category_id}/products", response_model=List[schemas.Product])
def get_products_by_category(category_id: int, db: Session = Depends(get_db)):
    return db.query(models.Product).filter(models.Product.category_id == category_id).all()
