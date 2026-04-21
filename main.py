from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from passlib.context import CryptContext
import uuid
from typing import List

import models
import schemas
from database import engine, get_db

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="onShop Backend API")

# Setup CORS to allow React frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

@app.post("/api/register/customer", response_model=schemas.CustomerResponse)
def register_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    # Check if email exists in Customer or Shop
    db_customer = db.query(models.Customer).filter(models.Customer.email == customer.email).first()
    db_shop = db.query(models.Shop).filter(models.Shop.email == customer.email).first()
    
    if db_customer or db_shop:
        raise HTTPException(status_code=400, detail="Email already registered")
        
    # Create new customer
    hashed_password = get_password_hash(customer.password)
    new_customer = models.Customer(
        first_name=customer.first_name,
        last_name=customer.last_name,
        email=customer.email,
        password_hash=hashed_password
    )
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    
    return new_customer

@app.post("/api/register/shop", response_model=schemas.ShopResponse)
def register_shop(shop: schemas.ShopCreate, db: Session = Depends(get_db)):
    # Check if email exists in Customer or Shop
    db_customer = db.query(models.Customer).filter(models.Customer.email == shop.email).first()
    db_shop = db.query(models.Shop).filter(models.Shop.email == shop.email).first()
    
    if db_customer or db_shop:
        raise HTTPException(status_code=400, detail="Email already registered")
        
    hashed_password = get_password_hash(shop.password)
    new_shop = models.Shop(
        store_name=shop.store_name,
        store_category=shop.store_category,
        description=shop.description,
        first_name=shop.first_name,
        last_name=shop.last_name,
        email=shop.email,
        password_hash=hashed_password,
        address=shop.address,
        city=shop.city,
        pincode=shop.pincode
    )
    db.add(new_shop)
    db.commit()
    db.refresh(new_shop)
    
    return new_shop

@app.post("/api/login", response_model=schemas.TokenResponse)
def login(request: schemas.LoginRequest, db: Session = Depends(get_db)):
    # Check Customer
    user = db.query(models.Customer).filter(models.Customer.email == request.email).first()
    role = "customer"
    
    # Check Shop if no Customer found
    if not user:
        user = db.query(models.Shop).filter(models.Shop.email == request.email).first()
        role = "shop"
    
    if not user or not verify_password(request.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
        
    # Generate a simple session token using UUID
    token = str(uuid.uuid4())
    
    return schemas.TokenResponse(
        access_token=token,
        token_type="bearer",
        user_id=user.id,
        first_name=user.first_name,
        role=role
    )

@app.get("/")
def read_root():
    return {"message": "Welcome to onShop API"}

@app.get("/api/shops", response_model=List[schemas.ShopResponse])
def get_all_shops(db: Session = Depends(get_db)):
    shops = db.query(models.Shop).all()
    return shops

@app.get("/api/shops/{shop_id}", response_model=schemas.ShopResponse)
def get_shop(shop_id: int, db: Session = Depends(get_db)):
    shop = db.query(models.Shop).filter(models.Shop.id == shop_id).first()
    if not shop:
        raise HTTPException(status_code=404, detail="Shop not found")
    return shop
