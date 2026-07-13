from fastapi import FastAPI

from . import store
from .models import Podcast

# build variant 5
app = FastAPI(title="Podcast service", version="0.1.5")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/podcasts")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/podcasts")
def create(item: Podcast):
    store.add(item.name)
    return item
