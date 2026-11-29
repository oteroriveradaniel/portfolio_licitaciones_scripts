from pymongo import MongoClient
import os

def get_connection():
   CONNECTION_STRING = os.getenv("MONGODB_URI")
   client = MongoClient(CONNECTION_STRING)
   return client

def load_data(data, connection, collection):
    try: 
        database = connection.get_database("licitaciones")
        db_collection = database.get_collection(collection)

        print("Cargando datos en", collection, "...")

        for contrato in data:
            if contrato:
                database_item = db_collection.find_one({"identifier": contrato["identifier"]})
                if not database_item:
                    print(contrato)
                    db_collection.insert_one(contrato)

    except Exception as e:
        raise Exception(e)