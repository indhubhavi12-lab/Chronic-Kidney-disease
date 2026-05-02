from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ckd_db"]

db.records.insert_one({
    "glucose": data[0],
    "urea": data[1],
    "result": result
})