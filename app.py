
from fastapi import FastAPI
import requests
from pydantic import BaseModel

app = FastAPI()

@app.post("/scrape")
async def scrape_facebook(data: BaseModel):
    # Lógica de scraping
    return {"message": "Scraping iniciado"}
