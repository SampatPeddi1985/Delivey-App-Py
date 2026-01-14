from fastapi import APIRouter
from app.models import Restaurant, MenuItem, Order
from app.database import (
    restaurant_collection,
    menu_collection,
    order_collection
)

router = APIRouter()


# ----------------------------
# Get all restaurants
# ----------------------------
@router.get("/api/restaurants")
async def get_restaurants():
    result = []
    async for r in restaurant_collection.find():
        r["_id"] = str(r["_id"])
        result.append(r)
    return result


# ----------------------------
# Add restaurant (optional)
# ----------------------------
@router.post("/api/restaurants")
async def create_restaurant(restaurant: Restaurant):
    await restaurant_collection.insert_one(restaurant.dict())
    return {"message": "Restaurant created"}


# ----------------------------
# Get menu by restaurant
# ----------------------------
@router.get("/api/menu/{restaurant_name}")
async def get_menu(restaurant_name: str):
    result = []
    async for m in menu_collection.find({"restaurant_id": restaurant_name}):
        m["_id"] = str(m["_id"])
        result.append(m)
    return result


# ----------------------------
# Add menu item (optional)
# ----------------------------
@router.post("/api/menu")
async def create_menu_item(item: MenuItem):
    await menu_collection.insert_one(item.dict())
    return {"message": "Menu item added"}


# ----------------------------
# Create order
# ----------------------------
@router.post("/api/orders")
async def create_order(order: Order):
    await order_collection.insert_one(order.dict())
    return {"message": "Order placed successfully"}

