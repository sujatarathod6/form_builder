from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API Gateway", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "healthy", "service": "gateway"}

@app.get("/api/health")
def api_health():
    return {"status": "healthy"}

# Import routers here when ready
# from app.api import auth, templates, artifacts
# app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
