"""
IntelliCode Framework — FastAPI Application Entry Point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.api.v1.routes import auth, projects, repositories, analysis, documentation, diagrams, apidocs, testcases, explanations, export
from app.db.database import engine, Base
from app.utils.logger import logger

# Create all tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="IntelliCode Framework API",
    description="AI-powered Developer Copilot for Existing Codebases",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# CORS
origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files for uploads
os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Include routers
API_PREFIX = "/api/v1"
app.include_router(auth.router, prefix=f"{API_PREFIX}/auth", tags=["Authentication"])
app.include_router(projects.router, prefix=f"{API_PREFIX}/projects", tags=["Projects"])
app.include_router(repositories.router, prefix=f"{API_PREFIX}/repositories", tags=["Repositories"])
app.include_router(analysis.router, prefix=f"{API_PREFIX}/analysis", tags=["Analysis"])
app.include_router(documentation.router, prefix=f"{API_PREFIX}/documentation", tags=["Documentation"])
app.include_router(diagrams.router, prefix=f"{API_PREFIX}/diagrams", tags=["Diagrams"])
app.include_router(apidocs.router, prefix=f"{API_PREFIX}/apidocs", tags=["API Documentation"])
app.include_router(testcases.router, prefix=f"{API_PREFIX}/testcases", tags=["Test Cases"])
app.include_router(explanations.router, prefix=f"{API_PREFIX}/explanations", tags=["Code Explanations"])
app.include_router(export.router, prefix=f"{API_PREFIX}/export", tags=["Export"])


@app.get("/")
def root():
    return {"message": "IntelliCode Framework API", "version": "1.0.0", "status": "running"}


@app.get("/health")
def health():
    return {"status": "healthy"}
