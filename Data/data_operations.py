import json, os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# FILE_PATH = os.path.join(BASE_DIR, "students.json")
FILE_PATH = os.path.join(BASE_DIR, "students.json")


# function to save 'data' to students.json file.
def save_data(data):
    with open(FILE_PATH, 'w') as f:
        json.dump(data, f)


# function to load data from students.json file.
def load_data():
    try:
        with open(FILE_PATH, 'r') as f:
            data = json.load(f)
            return data
    except:
        return {}
