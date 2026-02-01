from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["Task_DB"]
task_collection = db["Tasks"]
