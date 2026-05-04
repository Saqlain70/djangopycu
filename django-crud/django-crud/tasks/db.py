from pymongo import MongoClient
from django.conf import settings

_client = None

def get_db():
    global _client
    if _client is None:
        _client = MongoClient(settings.MONGODB_URI)
    return _client["django_crud"]

def get_tasks_collection():
    return get_db()["tasks"]
