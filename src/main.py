from typing import Annotated, List, Dict

from fastapi import FastAPI, HTTPException
from fastapi.params import Header
from pydantic import BaseModel
from http import HTTPStatus

app= FastAPI()

@app.get("/root")
async def root():
    return {"message": "Hello world"}

@app.get("/greet/{name}/{id}")
async def greet_name(name: str, id: int, losses: int= None) -> dict:
    return {"message": f"Hello there, {name} - {id}!", "losses": losses if losses is not None else "Losses not mentioned!"}

class Fighter(BaseModel):
    name: str
    wins: int
    losses: int

@app.post("/fight")
async def fight(fighter_data: Fighter):
    return fighter_data.model_dump()

@app.get("/headers")
async def headers(message: Annotated[str | None, Header()]= None):
    return {
        "X-Custom-Message": message if message is not None else "No message"
    }

# ---- UFC MMA Backend ----
data= [
  {
    "id": 1,
    "name": "Jon Jones",
    "weightClass": "Heavyweight",
    "country": "USA",
  },
  {
    "id": 2,
    "name": "Islam Makhachev",
    "weightClass": "Lightweight",
    "country": "Russia",
  },
  {
    "id": 3,
    "name": "Alex Pereira",
    "weightClass": "Light Heavyweight",
    "country": "Brazil",
  },
  {
    "id": 4,
    "name": "Ilia Topuria",
    "weightClass": "Lightweight",
    "country": "Spain",
  },
  {
    "id": 5,
    "name": "Sean O'Malley",
    "weightClass": "Bantamweight",
    "country": "USA",
  },
  {
    "id": 6,
    "name": "Zhang Weili",
    "weightClass": "Women's Strawweight",
    "country": "China",
  },
  {
    "id": 7,
    "name": "Khabib Nurmagomedov",
    "weightClass": "Lightweight",
    "country": "Russia",
  },
  {
    "id": 8,
    "name": "Leon Edwards",
    "weightClass": "Welterweight",
    "country": "UK",
  },
  {
    "id": 9,
    "name": "Amanda Nunes",
    "weightClass": "Women's Bantamweight",
    "country": "Brazil",
  },
  {
    "id": 10,
    "name": "Dricus du Plessis",
    "weightClass": "Middleweight",
    "country": "South Africa",
  }
]

class FighterModel(BaseModel):
    id: int
    name: str
    weightClass: str
    country: str

class AddFighter(BaseModel):
    name: str
    country: str
    weightClass: str

class UpdateFighter(BaseModel):
    name: str
    country: str
    weightClass: str

@app.get("/fighters", response_model= List[FighterModel], status_code= HTTPStatus.OK)
async def get_all_fighters():
    return data

@app.get("/fighters/{id}", response_model= FighterModel | Dict, status_code= HTTPStatus.OK)
async def get_fighter_by_id(id: int):
    for d in data:
        if d["id"] == id:
            return d

    raise HTTPException(status_code= HTTPStatus.NOT_FOUND.value, detail= "Fighter not found!")

@app.post("/fighters", response_model= Dict, status_code= HTTPStatus.CREATED)
async def add_fighter(fighter_data: AddFighter):
    data.append({
        **fighter_data.model_dump(),
        "id": len(data) + 1
    })

    return {
        "message": "Successfully inserted the fighter"
    }

@app.put("/fighters/{id}", response_model= FighterModel, status_code= HTTPStatus.OK)
async def update_fighter_by_id(id: int, fighter_data: UpdateFighter):
    for d in data:
        if d["id"] == id:
            d["name"]= fighter_data.name
            d["country"]= fighter_data.country
            d["weightClass"]= fighter_data.weightClass

            return d

    raise HTTPException(status_code= HTTPStatus.NOT_FOUND.value, detail= "Fighter not found!")

@app.delete("/fighters/{id}", response_model= FighterModel, status_code= HTTPStatus.OK)
async def delete_fighter_by_id(id: int):
    for d in data:
        if d["id"] == id:
            data.remove(d)

            return d

    raise HTTPException(status_code= HTTPStatus.NOT_FOUND.value, detail= "Fighter not found!")
