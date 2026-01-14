from pydantic import BaseModel
from typing import List


class User(BaseModel):
    email: str
    password: str


class Restaurant(BaseModel):
    name: str
    category: str


class MenuItem(BaseModel):
    restaurant_id: str
    name: str
    price: int


class OrderItem(BaseModel):
    name: str
    price: int


class Order(BaseModel):
    restaurant: str
    items: List[OrderItem]
    total: int
    address: str

