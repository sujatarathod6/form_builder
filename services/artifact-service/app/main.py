from fastapi import FastAPI

app = FastAPI(title="Artifact Service", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "healthy", "service": "artifact-service"}

@app.get("/artifacts")
def list_artifacts():
    return {"artifacts": []}
