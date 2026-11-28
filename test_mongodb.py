from pymongo import MongoClient
uri = "mongodb+srv://neelpatel7030078022_db_user:tyunxSs9ngIgwLEy@cluster0.dootpqe.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)