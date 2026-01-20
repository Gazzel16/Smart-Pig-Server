from fastapi import FastAPI
from database import Base, engine

from routes.cages_route import router as cage_router
from routes.pigs_route import router as pig_router
from routes.pigs_scan_route import router as qr_route
from routes.chat_bot_route import router as chat_bot_route
from routes.environment_alert_route import router as environment_alert_route
from routes.auth_route import router as auth_route
from routes.pig_history_route import router as pig_history_route
from routes.feeding_schedule_routes import router as feeding_router
from routes.relay_routes import router as relay_router

from fastapi.staticfiles import StaticFiles
from config.trigger_notification_config import run_notification

from fastapi.security import OAuth2PasswordBearer

# ---------------- CREATE DATABASE TABLES ----------------
Base.metadata.create_all(bind=engine)

# ---------------- INITIALIZE APP ----------------
app = FastAPI(
    title="Smart Pig Server",
    description="Smart Pig",
    version="1.0.0"
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
app.mount("/static", StaticFiles(directory="static"), name="static")

# ---------------- INITIALIZE ROUTES ENDPOINT ----------------
app.include_router(cage_router, prefix="/api/cages", tags=["Cages"])
app.include_router(pig_router, prefix="/api/pigs", tags=["Pigs"])
app.include_router(qr_route, prefix="/api/pig_scan", tags=["Pigs Qr Code"])
app.include_router(chat_bot_route, prefix="/api/chat_bot", tags=["ChatBot"])
app.include_router(environment_alert_route, prefix="/api/environment_alert_notif")
app.include_router(auth_route, prefix="/api/authentication")
app.include_router(pig_history_route, prefix="/api/pigs/health-history")
app.include_router(feeding_router, prefix="/api/feeding_schedule")
app.include_router(relay_router, prefix="/api", tags=["Relay"])


# ---------------- ROOT ENDPOINT ----------------
@app.get("/")
def root():
    return {"message": "Welcome to MuntiRent API!"}

@app.on_event("startup")
def startup_event():
    run_notification()