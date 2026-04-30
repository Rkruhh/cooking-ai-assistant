from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from dotenv import load_dotenv
import os

# Load environment variables before importing routers,
# since services read env vars at module level.
load_dotenv()

from routers import stt, recipe, tts, steps

# Initialize FastAPI app
app = FastAPI(
    title="AI Cooking Assistant API",
    description="Backend API for AI Cooking Assistant",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(stt.router, prefix="/api/stt", tags=["Speech-to-Text"])
app.include_router(recipe.router, prefix="/api/recipe", tags=["Recipe"])
app.include_router(tts.router, prefix="/api/tts", tags=["Text-to-Speech"])
app.include_router(steps.router, prefix="/api/steps", tags=["Steps"])


@app.get("/")
async def root():
    return JSONResponse({"message": "AI Cooking Assistant API", "status": "running"})


@app.get("/health")
async def health_check():
    return JSONResponse({"status": "healthy"})


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )

