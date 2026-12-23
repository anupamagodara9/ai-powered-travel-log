# TravelMate AI — AI-Powered Travel Log Companion

An AI-powered travel journal designed to help users document their journeys, organize travel memories, manage destinations, and discover meaningful insights from their travel experiences.

The project is being developed as a full-stack application using **FastAPI, React, and Llama**.

## Project Status

Currently under development.

- [x] Milestone 1: Project initialization and planning
- [x] Milestone 2: Database design and documentation
- [ ] Milestone 3: FastAPI backend foundation (in progress)

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| ASGI Server | Uvicorn |
| Configuration Management | Pydantic Settings |
| Frontend | React |
| AI / LLM | Llama |
| Database | PostgreSQL |
| Version Control | Git and GitHub |

## Project Structure

```text
ai-powered-travel-log/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── health.py
│   │   ├── core/
│   │   │   └── config.py
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── .env.example
│
├── docs/
│   ├── 01-project-overview.md
│   ├── 02-requirements.md
│   ├── 03-system-architecture.md
│   ├── 04-database-design.md
│   ├── decisions/
│   └── diagrams/
│
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

Ensure the following are installed:

- Python 3.12 or later
- Git
- Visual Studio Code or another code editor

### 1. Clone the repository

```bash
git clone https://github.com/anupamagodara9/ai-powered-travel-log.git
cd ai-powered-travel-log
```

### 2. Navigate to the backend

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a local `.env` file using the example configuration.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

The `.env` file contains local application configuration:

```env
APP_NAME=TravelMate AI
APP_VERSION=1.0.0
DEBUG=True
```

Do not commit `.env` or other files containing secrets to version control.

### 6. Start the backend server

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

`http://127.0.0.1:8000`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/api/v1/health` | Backend health check |

### Interactive API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Project Documentation

Detailed project documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| [Project Overview](docs/01-project-overview.md) | Project vision and objectives |
| [Requirements](docs/02-requirements.md) | Functional and non-functional requirements |
| [System Architecture](docs/03-system-architecture.md) | Application architecture |
| [Database Design](docs/04-database-design.md) | Database schema and relationships |
| [Technology Stack ADR](docs/decisions/ADR-001-technology-stack.md) | Technology selection decisions |
| [Database Design ADR](docs/decisions/ADR-002-database-design.md) | Database design decisions |

## Development

The project follows a milestone-based development approach. Features are implemented incrementally, documented, and tracked using GitHub Issues and pull requests.

---

**TravelMate AI** — Turning travel experiences into organized, meaningful memories.