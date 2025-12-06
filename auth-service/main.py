from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import hashlib
import jwt
import datetime

app = FastAPI()
SECRET = "myjwtsecret"
users = {}

class User(BaseModel):
    username: str
    password: str
    email: str

@app.post("/signup")
def signup(user: User):
    if user.username in users:
        raise HTTPException(400, "User already exists")
    users[user.username] = hashlib.sha256(user.password.encode()).hexdigest()
    return {"message": "Signup successful"}

@app.post("/login")
def login(user: User):
    if user.username not in users:
        raise HTTPException(400, "Invalid username")
    if users[user.username] != hashlib.sha256(user.password.encode()).hexdigest():
        raise HTTPException(400, "Invalid password")
    token = jwt.encode(
        {"user": user.username, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)},
        SECRET
    )
    return {"token": token}
