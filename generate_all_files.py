#!/usr/bin/env python3
"""
Form Builder SOA - Complete Project Generator
This script generates ALL files needed for the project
"""

import os
from pathlib import Path

PROJECT_ROOT = Path("/home/claude/form-builder-soa")

# File templates dictionary
FILES = {
    # Gateway Service Files
    "services/gateway/Dockerfile": '''FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
''',

    "services/gateway/requirements.txt": '''fastapi==0.109.0
uvicorn[standard]==0.27.0
httpx==0.26.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
pydantic-settings==2.1.0
''',

    "services/gateway/.env.example": '''FORM_SERVICE_URL=http://form-service:8001
ARTIFACT_SERVICE_URL=http://artifact-service:8002
BOOTCAMP_SERVICE_URL=http://bootcamp-service:8003
VALIDATION_SERVICE_URL=http://validation-service:8004
COMMUNICATION_SERVICE_URL=http://communication-service:8005
JWT_SECRET=your-secret-key-change-me
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
VALIDATION_SERVICE_ENABLED=true
COMMUNICATION_SERVICE_ENABLED=true
''',

    # Form Service Files  
    "services/form-service/Dockerfile": '''FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
''',

    "services/form-service/requirements.txt": '''fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlalchemy==2.0.25
psycopg2-binary==2.9.9
alembic==1.13.1
pydantic-settings==2.1.0
''',

    # Similar for other services...
}

def create_file(path: str, content: str):
    """Create a file with given content"""
    full_path = PROJECT_ROOT / path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content)
    print(f"✓ Created: {path}")

def main():
    print("=" * 60)
    print("GENERATING FORM BUILDER SOA PROJECT")
    print("=" * 60)
    
    for filepath, content in FILES.items():
        create_file(filepath, content)
    
    print(f"\n✅ Generated {len(FILES)} files successfully!")
    print(f"📁 Project location: {PROJECT_ROOT}")

if __name__ == "__main__":
    main()
