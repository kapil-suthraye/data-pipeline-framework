import json 
import os 

TRACKER_FILE = "data/last_processed.json"

def get_last_processed_timestamp():
    if not os.path.exists(TRACKER_FILE):
        return None 
    with open(TRACKER_FILE, "r") as track_file :
        data = json.load(track_file)
        return data.get("last_processed")

def update_last_processed_timestamp(timestamp):
    with open(TRACKER_FILE, "w") as track_file:
        json.dump({"last_processed": timestamp}, track_file)