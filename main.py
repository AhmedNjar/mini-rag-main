from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv("assets/.env")


from routes.base import base_router

app = FastAPI()

app.include_router(base_router)