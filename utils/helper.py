from logger_config import logger
from fastapi import HTTPException


def search_by_id(data, id):
    for soldier in data:
        if soldier["id"] == id:
            logger.info(f"ID found successfully - {id}")
            return soldier
    else:
        logger.warning(f"ID not found - {id}")
        raise HTTPException(404, detail=f"Soldier not found - {id}")


def create_correct_body(id, full_name, personal_number):
    try:
        id = int(id)
    except TypeError:
        logger.warning(f"The ID {id} is not number")
        raise TypeError(f"The ID {id} is not number")

    try:
        personal_number = int(personal_number)
    except TypeError:
        logger.warning(f"The personal number {personal_number} is not number")
        raise TypeError(f"The personal number {personal_number} is not number")

    return {"id": id, "full_name": full_name, "personal_number": personal_number}
