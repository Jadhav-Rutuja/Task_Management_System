from pymongo import MongoClient

# Connect to local MongoDB
client = MongoClient("mongodb://127.0.0.1:27017/")

# Select database
db = client["Task_DB"] 

user_collection = db["Users"]
