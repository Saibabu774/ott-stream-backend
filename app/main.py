from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

from app.routers import (
    auth,
    users,
    subscription,
    content,
    streaming,
    profile,
    admin,
    api_keys,
)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="OTT Streaming Platform API",
    version="1.0.0",
    description="Secure Video & Music Streaming Platform using JWT and API Keys",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(subscription.router, prefix="/subscription", tags=["Subscription"])
app.include_router(content.router, prefix="/content", tags=["Content"])
app.include_router(streaming.router, prefix="/stream", tags=["Streaming"])
app.include_router(profile.router, prefix="/profile", tags=["Profile"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])
app.include_router(api_keys.router, prefix="/apikey", tags=["API Keys"])


@app.get("/")
def root():
    return {
        "message": "OTT Streaming Platform API Running Successfully",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }