from motor.motor_asyncio import AsyncIOMotorClient

client = AsyncIOMotorClient("mongodb://localhost:27017")
database = client["deliveryapp"]  # all lowercase!

user_collection = database["users"]
restaurant_collection = database["restaurants"]
menu_collection = database["menus"]
order_collection = database["orders"]

