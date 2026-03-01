# Form Builder Platform - Service-Oriented Architecture

A production-ready form builder platform with microservices architecture, featuring split-screen artifact editing with bootcamp support.

## 🏗️ Architecture

- **Gateway Service** (Port 8000) - API Gateway & Orchestrator
- **Form Service** (Port 8001) - Template management
- **Artifact Service** (Port 8002) - User artifact instances
- **Bootcamp Service** (Port 8003) - Support content
- **Validation Service** (Port 8004) - Artifact validation (optional)
- **Communication Service** (Port 8005) - Notifications (optional)
- **Frontend** (Port 5173) - React + TypeScript

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- 8GB RAM minimum
- Ports 5173, 8000-8005, 5432-5434 available

### Run Everything
```bash
# 1. Clone and navigate
cd form-builder-soa

# 2. Start all services
docker-compose up -d

# 3. Wait for services to be healthy (30-60 seconds)
docker-compose ps

# 4. Access the application
open http://localhost:5173
```

### Check Service Health
```bash
# Gateway
curl http://localhost:8000/health

# Form Service
curl http://localhost:8001/health

# Artifact Service
curl http://localhost:8002/health

# Bootcamp Service
curl http://localhost:8003/health

# Validation Service
curl http://localhost:8004/health

# Communication Service
curl http://localhost:8005/health
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f gateway
docker-compose logs -f form-service
docker-compose logs -f frontend
```

### Stop Services
```bash
docker-compose down

# Remove volumes (reset databases)
docker-compose down -v
```

## 📚 API Documentation

Once services are running:
- Gateway API Docs: http://localhost:8000/docs
- Form Service Docs: http://localhost:8001/docs
- Artifact Service Docs: http://localhost:8002/docs
- Bootcamp Service Docs: http://localhost:8003/docs
- Validation Service Docs: http://localhost:8004/docs
- Communication Service Docs: http://localhost:8005/docs

## 🔐 Default Credentials

### Admin User
- Email: admin@example.com
- Password: admin123

### Regular User
- Email: user@example.com
- Password: user123

**Note:** These are created automatically on first run. Change in production!

## 🧪 Testing the System

### 1. Create a Template (Admin)
```bash
# Login as admin
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"admin123"}'

# Save the token from response

# Create template
curl -X POST http://localhost:8000/api/templates \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Product Requirements",
    "description": "PRD Template",
    "sections": [
      {
        "title": "Overview",
        "description": "Product overview",
        "order_index": 1,
        "fields": [
          {
            "label": "Product Name",
            "field_type": "text",
            "is_required": true,
            "order_index": 1
          }
        ]
      }
    ]
  }'
```

### 2. Create Artifact (User)
```bash
# Login as user
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"user123"}'

# Create artifact
curl -X POST http://localhost:8000/api/artifacts \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "template_id": 1,
    "title": "My Product PRD"
  }'
```

## 📁 Project Structure

```
form-builder-soa/
├── docker-compose.yml
├── README.md
├── services/
│   ├── gateway/              # API Gateway
│   ├── form-service/         # Template management
│   ├── artifact-service/     # Artifact instances
│   ├── bootcamp-service/     # Support content
│   ├── validation-service/   # Validation logic
│   └── communication-service/# Notifications
└── frontend/                 # React app
```

## 🛠️ Development

### Run Services Locally (Without Docker)

#### Backend Services
```bash
# Terminal 1: Form Service
cd services/form-service
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/form_db
alembic upgrade head
uvicorn app.main:app --reload --port 8001

# Repeat for other services (ports 8002, 8003, 8004, 8005)
```

#### Gateway
```bash
cd services/gateway
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export FORM_SERVICE_URL=http://localhost:8001
export ARTIFACT_SERVICE_URL=http://localhost:8002
export BOOTCAMP_SERVICE_URL=http://localhost:8003
export VALIDATION_SERVICE_URL=http://localhost:8004
export COMMUNICATION_SERVICE_URL=http://localhost:8005
uvicorn app.main:app --reload --port 8000
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 🔧 Configuration

### Environment Variables

Each service can be configured via environment variables. See individual service `.env.example` files.

Key variables:
- `DATABASE_URL` - PostgreSQL connection string
- `JWT_SECRET` - JWT signing key (change in production!)
- `VALIDATION_SERVICE_ENABLED` - Enable/disable validation
- `COMMUNICATION_SERVICE_ENABLED` - Enable/disable notifications

## 🎯 Key Features

### Split-Screen Editor
- Resizable panels using react-resizable-panels
- Left: Form sections with fields
- Right: Contextual bootcamp support content
- Auto-save every 2 seconds

### Rich Text Editor
- TipTap editor with formatting toolbar
- Bold, italic, lists, headings
- Clean HTML output

### Service Architecture
- Independent deployability
- No shared databases
- HTTP-based communication
- Optional/pluggable services

### Auto-Save
- Debounced auto-save (2 second delay)
- Visual feedback on save
- No data loss

### Validation
- Section-by-section validation
- Required field checking
- Visual feedback per section
- Pluggable validation logic

## 🐛 Troubleshooting

### Ports Already in Use
```bash
# Find process using port
lsof -i :8000  # or any other port
# Kill the process
kill -9 <PID>
```

### Database Connection Errors
```bash
# Reset databases
docker-compose down -v
docker-compose up -d
```

### Frontend Not Loading
```bash
# Rebuild frontend
docker-compose up -d --build frontend
```

### Service Won't Start
```bash
# Check logs
docker-compose logs -f <service-name>

# Restart specific service
docker-compose restart <service-name>
```

## 📊 Monitoring

### Database Access
```bash
# Form DB
docker exec -it form-builder-soa-form-db-1 psql -U postgres -d form_db

# Artifact DB
docker exec -it form-builder-soa-artifact-db-1 psql -U postgres -d artifact_db

# Bootcamp DB
docker exec -it form-builder-soa-bootcamp-db-1 psql -U postgres -d bootcamp_db
```

### View Database Tables
```sql
-- List tables
\dt

-- View template data
SELECT * FROM templates;

-- View sections
SELECT * FROM sections;

-- View artifacts
SELECT * FROM artifacts;
```

## 🚀 Production Deployment

### Security Checklist
- [ ] Change JWT_SECRET
- [ ] Change database passwords
- [ ] Enable HTTPS
- [ ] Set up proper CORS origins
- [ ] Enable rate limiting
- [ ] Set up monitoring/logging
- [ ] Use environment-specific configs
- [ ] Set up backups

### Scaling
- Each service can be scaled independently
- Use load balancer in front of gateway
- Database read replicas for heavy read services
- Redis cache for frequently accessed data

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Submit pull request

## 📝 License

MIT License - See LICENSE file

## 🆘 Support

For issues and questions:
- GitHub Issues: [Link]
- Documentation: [Link]
- Email: support@example.com
