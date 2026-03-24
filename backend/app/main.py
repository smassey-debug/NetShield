from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

from app.routes import auth
from app.routes import dashboard
from app.routes import mitigation
from app.routes import notifications
from app.routes import profile

from app.models import user


app = FastAPI(title="NetShield API")


# allow React frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# create database tables
Base.metadata.create_all(bind=engine)


# routes
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
app.include_router(mitigation.router, prefix="/mitigation", tags=["Mitigation"])
app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
app.include_router(profile.router, prefix="/profile", tags=["Profile"])


@app.get("/")
def root():
    return {"message": "NetShield API running"}