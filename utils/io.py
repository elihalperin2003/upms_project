import json


def read_file(path):
    with open(path, "r", encoding="utf8") as file:
        data: list = json.load(file)
        return data


def save_file(path, data):
    with open(path, "w", encoding="utf8") as file:
        json.dump(data, file, indent=4)
