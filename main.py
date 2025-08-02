from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routes import router as api_router

app = FastAPI()

app.mount("/static", StaticFiles(directory="frontend"), name="static")
app.include_router(api_router)