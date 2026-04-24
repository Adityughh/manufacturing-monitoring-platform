# Manufacturing Monitoring Platform

A full-stack, production-grade platform for real-time manufacturing operations monitoring — featuring a 5-level factory hierarchy, inventory management, a universal n8n data-ingestion pipeline, and **ATLAS**, an AI analytical agent powered by Anthropic's API, exposed as an MCP server.

---

## Architecture Overview

```
organisation
└── plant
    └── division
        └── line
            └── asset
```

The platform is split into three Django apps + a React frontend + an n8n workflow engine + the ATLAS MCP server.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django, Django REST Framework, JWT auth |
| Frontend | React, Axios, React Router |
| AI Agent | Anthropic API (Claude), MCP Protocol |
| Data Ingestion | n8n (webhooks, REST, PostgreSQL) |
| Database | PostgreSQL |
| Auth | JWT (rotation + blacklisting via SimpleJWT) |
| DevOps | Docker, Docker Compose |

---

## Project Structure

```
manufacturing-monitoring-platform/
├── backend/
│   ├── core/                   # Django project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── hierarchy/              # App 1: Org > Plant > Division > Line > Asset
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── permissions.py
│   ├── inventory/              # App 2: Inventory tracking & auditing
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   └── urls.py
│   ├── atlas/                  # App 3: ATLAS AI agent (MCP server)
│   │   ├── agent.py
│   │   ├── mcp_server.py
│   │   └── tools.py
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── HierarchyTree.jsx
│   │   │   ├── AssetCard.jsx
│   │   │   ├── InventoryTable.jsx
│   │   │   └── AtlasChat.jsx
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Hierarchy.jsx
│   │   │   └── Inventory.jsx
│   │   ├── api/
│   │   │   └── client.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── n8n/
│   └── workflows/
│       └── manufacturing_ingestion.json
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Getting Started

### Prerequisites

- Docker & Docker Compose
- Node.js 18+
- Python 3.11+
- An [Anthropic API key](https://console.anthropic.com/)

### 1. Clone & configure

```bash
git clone https://github.com/your-username/manufacturing-monitoring-platform.git
cd manufacturing-monitoring-platform
cp .env.example .env
# Fill in ANTHROPIC_API_KEY, DB credentials, SECRET_KEY
```

### 2. Start with Docker Compose

```bash
docker-compose up --build
```

This starts:
- `db` — PostgreSQL on port 5432
- `backend` — Django API on port 8000
- `frontend` — React dev server on port 5173
- `n8n` — n8n workflow engine on port 5678
- `atlas` — ATLAS MCP server on port 8001

### 3. Run migrations & create superuser

```bash
docker-compose exec backend python manage.py migrate
docker-compose exec backend python manage.py createsuperuser
```

### 4. Access the apps

| Service | URL |
|---------|-----|
| React Frontend | http://localhost:5173 |
| Django Admin | http://localhost:8000/admin |
| API (DRF) | http://localhost:8000/api/ |
| n8n Dashboard | http://localhost:5678 |
| ATLAS MCP | http://localhost:8001 |

---

## Key Features

### Hierarchy & Monitoring App
- Full CRUD for the 5-level factory hierarchy
- JWT authentication with token rotation and blacklisting
- Granular per-user access control via Django Admin
- Real-time asset status monitoring

### Storage & Inventory App
- Track and audit inventory records across plants and divisions
- Real-time updates via Django signals + WebSocket (Django Channels)
- Export reports to CSV

### ATLAS – AI Analytical Agent (MCP Server)
- Powered by Anthropic's Claude via the Anthropic API
- Exposed as an MCP server for tool-use integration
- Analyzes billions of manufacturing records
- Surfaces anomalies, trends, and operational insights on demand

### Universal n8n Data Ingestion
- Ingest manufacturing data from webhooks, REST APIs, and PostgreSQL
- Zero per-client custom code — configure via n8n UI
- Workflow JSON included in `/n8n/workflows/`

---

## API Reference

### Authentication

```
POST /api/auth/token/         — obtain JWT pair
POST /api/auth/token/refresh/ — refresh access token
POST /api/auth/token/blacklist/ — logout / blacklist refresh token
```

### Hierarchy Endpoints

```
GET/POST   /api/hierarchy/organisations/
GET/PUT/DELETE /api/hierarchy/organisations/<id>/
GET/POST   /api/hierarchy/plants/
GET/POST   /api/hierarchy/divisions/
GET/POST   /api/hierarchy/lines/
GET/POST   /api/hierarchy/assets/
```

### Inventory Endpoints

```
GET/POST   /api/inventory/items/
GET        /api/inventory/audit-log/
```

### ATLAS MCP Endpoints

```
POST /mcp/query   — send a natural language analytics query
GET  /mcp/tools   — list available ATLAS tools
```

---

## Environment Variables

```env
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=manufacturing_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432

# Anthropic
ANTHROPIC_API_KEY=sk-ant-...

# JWT
JWT_ACCESS_TOKEN_LIFETIME_MINUTES=60
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7
```

---

## License

MIT
