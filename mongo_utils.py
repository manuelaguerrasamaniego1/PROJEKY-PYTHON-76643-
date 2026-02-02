from pymongo import MongoClient

URI = "mongodb://localhost:27017/"
DB_NAME = "projekt_python"
COLLECTION_NAME = "dane"
 
def json_to_mongo(data):
    try:
        client = MongoClient(URI)
        db = client[DB_NAME]
        collection = db[COLLECTION_NAME]

        collection.delete_many({})
        result = collection.insert_many(data)

        print(f"Zapisano {len(result.inserted_ids)} rekordów do MongoDB")

    except Exception as e:
        print("Błąd MongoDB:", e)


def mongo_to_json():
    try:
        client = MongoClient(URI)
        db = client[DB_NAME]
        collection = db[COLLECTION_NAME]

        data = list(collection.find({}, {"_id": 0}))
        print(f"Odczytano {len(data)} rekordów z MongoDB")

        return data

    except Exception as e:
        print("Błąd MongoDB:", e)

    return []
