import os
import json
FILE_NAME = "watchlist.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r" , encoding="utf-8") as file:
            return json.load(file)
    else:
        return {}

def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)