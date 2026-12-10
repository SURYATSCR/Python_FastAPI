from fastapi import FastAPI
from model import Product

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

products = [

    Product("Mobile Phone", 1, "Electronics", 10),
    Product("Laptop", 2, "Electronics", 5),
    Product("Mercedes", 3, "Car", 15),
    Product("BMW", 4, "Car", 10),
    Product("Microsoft"and "Apple", 5, "Software", 20)
]


@app.get("/products")
async def getAllProducts():
    return products



@app.get("/products/{product_id}")
async def getProductById(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    return {"error": "Product not found"}

@app.post("/products")
async def addProduct(product: Product):
    products.append(product)
    return {"message": "Product added successfully", "product": product}
