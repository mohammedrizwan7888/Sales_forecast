from fastapi import FastAPI
from data.routes.forecast import router

app = FastAPI()
app.include_router(router)