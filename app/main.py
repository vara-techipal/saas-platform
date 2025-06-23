from fastapi import FastAPI
from app.routers.auth_native import router as native_auth

app = FastAPI()
app.include_router(native_auth)
