import json
from pymongo import MongoClient
from os import getenv


MONGO_URI = getenv("MONGO_URI", "mongodb://host.docker.internal:27017")

mongo_db = getenv("MONGO_DB", "testdb")
mongo_collection = getenv("MONGO_COLLECTION", "testcollection")

myclient = MongoClient(MONGO_URI)

db = myclient[mongo_db]


Collection = db[mongo_collection]

with open('employee_data_advanced.json',"r") as file:
    file_data = json.load(file)


ins_result = Collection.insert_many(file_data)
print(f"Data inserted to MongoDB. Documents inserted: {len(ins_result.inserted_ids)}")