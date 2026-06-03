import os
import json
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from utils.helper import search_by_id
from utils.io import read_file, save_file
from logger_config import logger
from utils.helper import create_correct_body

if not os.path.exists("soldiers.json"):
    logger.warning("File not found. Created a new file")
    with open("soldiers.json", "w", encoding="utf8") as file:
        file.write("[]")

path = "soldiers.json"

app = FastAPI()


@app.exception_handler(FileNotFoundError)
def file_not_found_exception(req: Request, e: FileNotFoundError):
    logger.error("File not found")
    return JSONResponse(status_code=500, content={"nsg": "Server internal Error"})


@app.exception_handler(json.JSONDecodeError)
def json_decode_exception(req: Request, e: FileNotFoundError):
    logger.error("json decode not working")
    return JSONResponse(status_code=404, content={"msg": "json decode not working"})


@app.get("/soldiers")
def show_all_soldiers():
    data = read_file(path)
    if len(data) == 0:
        logger.info("There is not soldiers")
    logger.info("Showing all soldiers from database")
    return data


@app.get("/soldiers/{id}")
def show_details_soldier(id: int):
    data = read_file(path)
    soldier = search_by_id(data, id)
    logger.info(f"Showing data of soldier - {id}")
    return soldier


@app.post("/soldiers")
def create_new_soldier(id: int, new_name: str, new_personal_number: str):
    data = read_file(path)
    body = create_correct_body(id, new_name, new_personal_number)
    data.append(body)
    save_file(path, data)
    logger.info(f"creating new soldier - {body["id"]}")


@app.put("/soldiers/{id}")
def update_details_soldier(id: int, new_name: str, new_personal_number: str):
    data = read_file(path)
    soldier = search_by_id(data, id)
    soldier["full_name"] = new_name
    soldier["personal_number"] = new_personal_number
    save_file(path, data)
    logger.info(f"Updating soldier detail - {id}")


@app.delete("/soldiers/{id}")
def delete_soldier(id: int):
    data = read_file(path)
    soldier = search_by_id(data, id)
    data.remove(soldier)
    save_file(path, data)
    logger.info(f"Deleting soldier - {id}")
