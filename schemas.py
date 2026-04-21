from pydantic import BaseModel
from typing import Optional

class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    email: str

class CustomerCreate(CustomerBase):
    password: str

class CustomerResponse(CustomerBase):
    id: int

    class Config:
        from_attributes = True

class ShopBase(BaseModel):
    store_name: str
    store_category: str
    description: Optional[str] = None
    first_name: str
    last_name: str
    email: str
    address: str
    city: str
    pincode: str

class ShopCreate(ShopBase):
    password: str

class ShopResponse(ShopBase):
    id: int

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    first_name: str
    role: str
