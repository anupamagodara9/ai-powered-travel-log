
# ADR-001: Technology Stack Selection

## 1. Status

Accepted – Initial technology selection for the MVP.

## 2. Context

The AI-Powered Travel Log application requires a technology stack that supports:

- REST API development.
- Structured travel data management.
- AI and LLM integration.
- Semantic retrieval of personal travel memories.
- Interactive web application development.
- Future cloud deployment and scalability.

The selected technologies should support rapid development while maintaining modularity, maintainability, and extensibility.

## 3. Technology Decisions

### 3.1 Backend Framework: FastAPI

Selected: Python with FastAPI.

Alternatives considered:

- Django
- Flask

Rationale:

- Native support for asynchronous endpoints.
- Automatic OpenAPI documentation.
- Pydantic-based request validation.
- Strong Python ecosystem for AI and data engineering.
- Lightweight framework suitable for modular API development.

Trade-offs:

- Requires additional decisions around authentication, ORM, and application structure.
- Provides fewer built-in features than Django.

### 3.2 Frontend Framework: React

Selected: React with TypeScript.

Alternatives considered:

- Angular
- Vue.js

Rationale:

- Component-based architecture.
- Reusable UI components.
- Large ecosystem.
- Strong integration with REST APIs.
- TypeScript provides compile-time type checking.

Trade-offs:

- Requires additional libraries for routing and application state management.

### 3.3 Database: PostgreSQL

Selected: PostgreSQL.

Alternatives considered:

- MySQL
- MongoDB

Rationale:

- Relational modelling supports structured travel records.
- ACID transactions provide reliable data management.
- Supports complex SQL queries and aggregations.
- Foreign keys enforce referential integrity.
- JSONB supports semi-structured attributes.
- pgvector can support vector similarity search.

Trade-offs:

- Requires schema design and database migrations.
- Schema changes need to be managed carefully.

### 3.4 ORM: SQLAlchemy

Selected: SQLAlchemy.

Rationale:

- Supports Python database interactions.
- Provides ORM and SQL expression capabilities.
- Integrates with PostgreSQL.
- Supports asynchronous database operations.
- Helps separate database access from business logic.

### 3.5 AI Architecture: LLM + Tool Calling + RAG

Selected: Hybrid retrieval architecture.

Rationale:

- SQL is suitable for structured travel information.
- Vector search supports semantic retrieval of personal memories.
- Tool calling allows the LLM to interact with controlled application functions.
- Combining retrieval approaches improves the relevance of responses.

Trade-offs:

- Requires careful retrieval design.
- LLM API usage introduces latency and operational costs.
- AI outputs require validation and grounding.

### 3.6 Containerisation: Docker

Selected: Docker.

Rationale:

- Consistent development and deployment environments.
- Simplifies application setup.
- Supports container-based cloud deployment.

### 3.7 Cloud Platform: AWS

Selected: AWS for planned deployment.

Rationale:

- Supports container hosting.
- Offers managed relational databases.
- Provides object storage and monitoring services.
- Integrates with CI/CD workflows.

## 4. Architecture Pattern

Selected: Modular Monolith.

Rationale:

- Keeps initial deployment simple.
- Allows separation of application modules.
- Reduces distributed system complexity.
- Supports future evolution into independent services if necessary.

## 5. Consequences

Positive consequences:

- Unified Python backend.
- Strong relational data management.
- Access to mature AI and data engineering libraries.
- Clear separation of application responsibilities.
- Straightforward initial deployment.

Trade-offs:

- Requires disciplined modular code organisation.
- AI API calls introduce external dependencies.
- PostgreSQL and pgvector require database configuration and maintenance.

## 6. Final Technology Stack

| Component | Selected Technology |
|---|---|
| Frontend | React + TypeScript |
| Backend | Python + FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Vector Search | pgvector |
| AI Integration | LLM + Tool Calling + RAG |
| Containerisation | Docker |
| Cloud | AWS |
| Version Control | Git + GitHub |
| CI/CD | GitHub Actions |
