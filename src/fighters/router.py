from typing import Dict, List

from fastapi import FastAPI, HTTPException, APIRouter
from http import HTTPStatus
from src.fighters.data import data
from src.fighters.models import FighterModel, AddFighter, UpdateFighter

fighters_router = APIRouter()

@fighters_router.get("/", response_model= List[FighterModel], status_code= HTTPStatus.OK)
async def get_all_fighters():
    return data

@fighters_router.get("/{id}", response_model= FighterModel | Dict, status_code= HTTPStatus.OK)
async def get_fighter_by_id(id: int):
    for d in data:
        if d["id"] == id:
            return d

    raise HTTPException(status_code= HTTPStatus.NOT_FOUND.value, detail= "Fighter not found!")

@fighters_router.post("/", response_model= Dict, status_code= HTTPStatus.CREATED)
async def add_fighter(fighter_data: AddFighter):
    data.append({
        **fighter_data.model_dump(),
        "id": len(data) + 1
    })

    return {
        "message": "Successfully inserted the fighter"
    }

@fighters_router.put("/{id}", response_model= FighterModel, status_code= HTTPStatus.OK)
async def update_fighter_by_id(id: int, fighter_data: UpdateFighter):
    for d in data:
        if d["id"] == id:
            d["name"]= fighter_data.name
            d["country"]= fighter_data.country
            d["weightClass"]= fighter_data.weightClass

            return d

    raise HTTPException(status_code= HTTPStatus.NOT_FOUND.value, detail= "Fighter not found!")

@fighters_router.delete("/{id}", response_model= FighterModel, status_code= HTTPStatus.OK)
async def delete_fighter_by_id(id: int):
    for d in data:
        if d["id"] == id:
            data.remove(d)

            return d

    raise HTTPException(status_code= HTTPStatus.NOT_FOUND.value, detail= "Fighter not found!")
