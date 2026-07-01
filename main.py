
# Import the FastAPI framework 
from fastapi import FastAPI,Depends ,HTTPException 
# Import Session type to explicitly declare our database connection variable type
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

# Import your Pydantic schema (used like a Zod/Joi schema for request body validation)
from models import Product 
# Import the database session factory and database engine created in database.py
from database import session  ,engine
# Import your SQLAlchemy database models (like Prisma or Sequelize models)
import database_models
# Initialize the FastAPI application instance (identical to writing: const app = express())
app= FastAPI()
app.add_middleware(
      CORSMiddleware,
      allow_origins=["http://localhost:3000"],
      allow_methods=["*"]
)
# @app.get("/")
# def greet():
#     return ("Jai shree ram ")

# products = [
#     Product(
#         id=101, 
#         name="Wireless Ergonomic Mouse", 
#         description="High-precision optical mouse with adjustable DPI and rechargeable battery.", 
#         price=45.99, 
#         quantity=120
#     ),
#     Product(
#         id=102, 
#         name="Mechanical Gaming Keyboard", 
#         description="RGB backlit keyboard with tactile blue switches and aluminum frame.", 
#         price=89.95, 
#         quantity=75
#     ),
#     Product(
#         id=103, 
#         name="UltraWide 4K Monitor", 
#         description="34-inch curved display with 144Hz refresh rate and HDR10 support.", 
#         price=349.99, 
#         quantity=30
#     ),
#     Product(
#         id=104, 
#         name="Noise-Canceling Headphones", 
#         description="Over-ear wireless headphones with active noise cancellation and 40-hour battery life.", 
#         price=129.00, 
#         quantity=50
#     ),
#     Product(
#         id=105, 
#         name="HD USB Webcam", 
#         description="1080p streaming webcam with built-in dual microphones and privacy cover.", 
#         price=39.99, 
#         quantity=200
#     )
# ]

# @app.get("/products")
# def get_all_products():
#     return products

# @app.get("/product/{id}")
# def get_product_byid(id:int):
#     for product in products:
#         if product.id==id:
#             return product
        
#     return "product not found"


# @app.post("/product")
# def add_new_product(product:Product):
#     products.append(product)
#     return product


# @app.put("/product")
# def update_product(id:int ,product:Product):
#     for i in range (len(products)):
#         if products[i].id==id:
#             products[i]=product
#             return "Product updated succesfully"
    
#     return "No product found "



# @app.delete("/product")
# def delete_product(id:int):
#     for i in range (len(products)):
#         if products[i].id==id:
#             del products[i]
#             return "Product deleted"
        

#     return "Product not found"    

#======================================#
# Sync operation: Creates tables in PostgreSQL if they don't exist (like prisma db push)
database_models.Base.metadata.create_all(bind=engine)

def get_db():
    db= session()
    try:
        yield db
    finally:
        db.close()


# Define a GET route at /products. response_model acts like an output serializer/filter.

@app.get("/products",response_model=list[Product])
def get_all_products(db:Session= Depends(get_db)):
    products_db=db.query(database_models.Product).all()


    #return the raw db rows 
    #db connection
    return products_db




@app.post("/products")
def add_product(product :Product ,db:Session= Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()

    return product 



@app.put("/product/{id}")
def  update_product(id:int ,product:Product,db:Session= Depends(get_db)):
                 db_product= db.query(database_models.Product).filter(database_models.Product.id==id).first()
                 if db_product:
                       db_product.name=product.name
                       db_product.description= product.description
                       db_product.price=product.price
                       db_product.quantity=product.quantity
                       
                       db.commit()
                       return "Product updated "
                 
                 else:
                       return "No product found "



@app.delete("/product/{id}")
def delete_product(id:int ,db:Session=Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
            db.delete(db_product)
            db.commit()

    else:
            
            return "No product found "