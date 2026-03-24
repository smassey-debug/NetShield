from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()


class Settings(BaseModel):

    ddos: list

    rates: list

    blacklist: List[str]

    whitelist: List[str]

    rules: list


stored_settings = {

    "ddos": [],

    "rates": [],

    "blacklist": [],

    "whitelist": [],

    "rules": []

}


@router.get("/")
def get_settings():

    return stored_settings



@router.post("/")
def save_settings(settings: Settings):

    global stored_settings

    stored_settings = settings.dict()

    return {

        "message":"saved",

        "data": stored_settings

    }