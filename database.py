from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("mongodb+srv://smeet8126_db_user:<db_password>@cluster0.zciaulu.mongodb.net/?appName=Cluster0")

client = MongoClient(MONGO_URL)
db = client["sustainable_coach"]

users = db["users"]
preferences = db["preferences"]
habits = db["habits"]
habit_logs = db["habit_logs"]
chat_history = db["chat_history"]
progress = db["progress"]