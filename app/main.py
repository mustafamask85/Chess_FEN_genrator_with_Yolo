from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chess import router

app = FastAPI(title="Chess Detection API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(router, prefix="/chess")