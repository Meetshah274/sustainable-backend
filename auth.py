from fastapi import APIRouter, HTTPException
from passlib.hash import bcrypt
from database import users
from models import UserCreate

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
def signup(user: UserCreate):

    # Check duplicate email
    if users.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed_password = bcrypt.hash(user.password)

    users.insert_one({
        "name": user.name,
        "email": user.email,
        "password_hash": hashed_password,
        "is_active": True
    })

    return {"message": "User registered successfully"}