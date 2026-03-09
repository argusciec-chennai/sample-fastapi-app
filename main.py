from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import logging

# ---------------------------------------------------
# Logging configuration
# ---------------------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("argus-demo")

# ---------------------------------------------------
# App Metadata
# ---------------------------------------------------

app = FastAPI(
    title="ARGUS Demo API",
    description="Demo application used for AI deployment documentation system.",
    version="1.0.0"
)

# ---------------------------------------------------
# Configuration (easy to modify in demo)
# ---------------------------------------------------

SERVICE_NAME = "ARGUS API"
ENVIRONMENT = "dev"
DEFAULT_GREETING = "Hello from ARGUS App"

# ---------------------------------------------------
# Models
# ---------------------------------------------------

class GreetingResponse(BaseModel):
    message: str
    timestamp: str


class HealthResponse(BaseModel):
    status: str
    service: str
    time: str


class User(BaseModel):
    id: int
    name: str
    email: str


# ---------------------------------------------------
# Fake database (for demo)
# ---------------------------------------------------

users_db = [
    {"id": 1, "name": "Alice", "email": "alice@argus.com"},
    {"id": 2, "name": "Bob", "email": "bob@argus.com"}
]

# ---------------------------------------------------
# Root Endpoint
# ---------------------------------------------------

@app.get("/", response_model=GreetingResponse)
def home():
    logger.info("Home endpoint called")

    return {
        "message": DEFAULT_GREETING,
        "timestamp": str(datetime.utcnow())
    }


# ---------------------------------------------------
# Health Endpoint
# ---------------------------------------------------

@app.get("/health", response_model=HealthResponse)
def health():
    logger.info("Health check executed")

    return {
        "status": "healthy",
        "service": SERVICE_NAME,
        "time": str(datetime.utcnow())
    }


# ---------------------------------------------------
# Get Users
# ---------------------------------------------------

@app.get("/users")
def get_users():
    logger.info("Fetching users")

    return {
        "count": len(users_db),
        "users": users_db
    }


# ---------------------------------------------------
# Add User
# ---------------------------------------------------

@app.post("/users")
def add_user(user: User):
    logger.info(f"Adding user {user.name}")

    users_db.append(user.dict())
    logger.info(f"Creating EC2 Instances")

    return {
        "message": "User added successfully",
        "user": user
    }


# ---------------------------------------------------
# Version Endpoint
# ---------------------------------------------------

@app.get("/version")
def version():
    return {
        "service": SERVICE_NAME,
        "version": app.version,
        "environment": ENVIRONMENT
    }
