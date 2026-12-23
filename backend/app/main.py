# import the fastapi class
from fastapi import FastAPI
from app.api.routes import health
from app.core.config import settings

# create an instance of the class fastapi
app = FastAPI(
    title=settings.app_name,
    description="An AI-powered travel log companion",
    version=settings.app_version,
    debug=settings.debug
)

# create an endpoint {this is a decorator}
@app.get("/")
def root():
    return {"message": "Welcome to TravelMate AI!"}



app.include_router(
    health.router,
    prefix="/api/v1"
)
