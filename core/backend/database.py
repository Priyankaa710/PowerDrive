#database connectivity
from pymongo import MongoClient

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")

db = client["power_drive"]

washing_centers = db["nashik_washing_centers"]
ev_car_showroom = db["ev_car_showrooms"]
ev_stores_collection = db["nashik_ev_stores"]
