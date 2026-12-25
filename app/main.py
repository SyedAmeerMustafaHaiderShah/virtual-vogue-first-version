from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.config import settings
from app.routers.female import router as female_router
from app.routers.male import router as male_router

# Ensure directories exist
Path("uploads").mkdir(parents=True, exist_ok=True)
Path("website").mkdir(parents=True, exist_ok=True)
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="Stateless Virtual Try-On API for South Asian Fashion with Body-Geometry Locking.",
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve generated results
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Mount your website directly!
app.mount("/studio", StaticFiles(directory="website", html=True), name="studio")

# Mount Routers
app.include_router(female_router)
app.include_router(male_router)


@app.get("/", tags=["Health"])
def health_check():
    return {
        "service": settings.PROJECT_NAME,
        "status": "online",
        "studio_url": "/studio",
        "docs_url": "/docs",
    }