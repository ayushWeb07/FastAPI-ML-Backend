from fastapi import FastAPI

from src.fighters.router import fighters_router

# configure the app
version= "v1"

app= FastAPI(
    title="Fighter API",
    description="Fighter API",
    version=version,
)

# register the routers
app.include_router(fighters_router, prefix=f"/api/{version}/fighters", tags=["fighters"])