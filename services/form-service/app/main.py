from fastapi import FastAPI

app = FastAPI(title="Form Service", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "healthy", "service": "form-service"}

@app.get("/templates")
def list_templates():
    return {"templates": []}

# Add your routes here
