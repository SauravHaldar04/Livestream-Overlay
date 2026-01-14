import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

# MongoDB connection
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
client = MongoClient(MONGO_URI)
db = client['rtsp_overlay_db']

# Collections
overlays_collection = db['overlays']
settings_collection = db['settings']

def get_overlays_collection():
    """Returns the overlays collection."""
    return overlays_collection

def get_settings_collection():
    """Returns the settings collection."""
    return settings_collection

def get_rtsp_url():
    """Get the current RTSP URL from settings."""
    settings = settings_collection.find_one({'_id': 'app_config'})
    if settings:
        return settings.get('rtsp_url', '')
    return ''

def set_rtsp_url(url):
    """Set the RTSP URL in settings."""
    settings_collection.update_one(
        {'_id': 'app_config'},
        {'$set': {'rtsp_url': url}},
        upsert=True
    )
