from fastapi import FastAPI
from .routers import bloge
from .routers import user



app = FastAPI()

app.include_router(bloge.router)
app.include_router(user.router)
