from fastapi import FastAPI

app = FastAPI(title="Bootcamp Service", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "healthy", "service": "bootcamp-service"}

@app.get("/content/section/{section_id}")
def get_bootcamp_content(section_id: int):
    return {"section_id": section_id, "content": "<p>Bootcamp content here</p>"}
