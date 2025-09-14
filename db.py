from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

# Connect to MongoDB Atlas Cluster
mongo_client = MongoClient(os.getenv("MONGO_URI"))

# Access the database
movie_finder_db = mongo_client["movie_finder_api"]

# Pick a new collection to operate on
movies_collection = movie_finder_db["movies"]
