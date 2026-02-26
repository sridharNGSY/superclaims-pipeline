from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="SuperClaims Pipeline")

app.include_router(router)