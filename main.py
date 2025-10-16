from fastapi import FastAPI
from .routers import bloge
from .routers import user
from .routers import Authentication


app = FastAPI()


app.include_router(Authentication.router)
app.include_router(bloge.router)
app.include_router(user.router)
