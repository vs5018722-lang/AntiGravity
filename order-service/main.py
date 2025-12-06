from fastapi import FastAPI, HTTPException, Depends, Header
import requests
import jwt

app = FastAPI()
SECRET = "myjwtsecret"

def verify_token(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(401, "Invalid token format")
    token = authorization.split(" ")[1]
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except:
        raise HTTPException(401, "Invalid token")

@app.post("/order/{product_id}", dependencies=[Depends(verify_token)])
def place_order(product_id: int):
    product = requests.get(f"http://localhost:8001/list").json()
    items = product["products"]
    matched = [p for p in items if p["id"] == product_id]
    if not matched:
        raise HTTPException(404, "Product not found")
    return {"message": "Order placed", "product": matched[0]}
