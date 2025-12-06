from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
import jwt

app = FastAPI()
SECRET = "myjwtsecret"
products = []

class Product(BaseModel):
    id: int
    name: str
    price: float

def verify_token(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(401, "Invalid token format")
    token = authorization.split(" ")[1]
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except:
        raise HTTPException(401, "Invalid token")

@app.post("/add", dependencies=[Depends(verify_token)])
def add_product(product: Product):
    products.append(product.dict())
    return {"message": "Product added", "products": products}

@app.get("/list", dependencies=[Depends(verify_token)])
def list_products():
    return {"products": products}
