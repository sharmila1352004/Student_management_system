
import json

def load_students():
    try:
        with open("students.json", "r") as file:
            Students = json.load(file)
            return Students

    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_students(Students):
    with open("students.json", "w") as file:
        json.dump(Students, file, indent=4)
