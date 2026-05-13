from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from app.models import RoleEnum, OrderStatusEnum

# ─── AUTH ───────────────────────────────────────────
class Token(BaseModel):
    access_token: str
    token_type: str

# ─── USERS ──────────────────────────────────────────
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    role: RoleEnum
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    is_active: Optional[bool] = None

# ─── PRODUCTS ───────────────────────────────────────
class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int
    category: str
    size: str

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    category: Optional[str] = None
    size: Optional[str] = None
    is_active: Optional[bool] = None

class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    stock: int
    category: str
    size: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# ─── ORDERS ─────────────────────────────────────────
class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int

class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    unit_price: float

    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    items: List[OrderItemCreate]

class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: OrderStatusEnum
    total: float
    created_at: datetime
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True

class OrderStatusUpdate(BaseModel):
    status: OrderStatusEnum

# ─── REPORTS ────────────────────────────────────────
class SalesReport(BaseModel):
    total_orders: int
    total_revenue: float
    average_order_value: float

class TopProduct(BaseModel):
    product_id: int
    name: str
    total_sold: int
    total_revenue: float