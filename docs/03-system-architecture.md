
# System Architecture – AI-Powered Travel Log

## 1. Introduction

This document describes the high-level system architecture of the AI-Powered Travel Log application.

The architecture defines the major components, their responsibilities, communication patterns, and interactions between the frontend, backend, database, and AI services.

## 2. Architecture Pattern

The application will initially follow a Modular Monolith architecture.

The backend will be deployed as a single application while maintaining logical separation between business domains such as travel management, analytics, authentication, and AI orchestration.

This approach provides maintainability and simplicity during initial development while allowing individual modules to evolve independently.

## 3. High-Level Architecture

The application consists of three primary layers:

### 3.1 Presentation Layer

Technology: React and TypeScript

Responsibilities:

- Provide the user interface.
- Display travel history and analytics.
- Allow users to create and manage trips.
- Provide an interactive conversational interface.
- Display AI-generated recommendations.
- Communicate with backend APIs over HTTPS.

### 3.2 Application Layer

Technology: Python and FastAPI

Responsibilities:

- Expose REST APIs.
- Validate incoming requests.
- Implement application business logic.
- Manage database interactions.
- Handle authentication and authorisation.
- Coordinate AI operations.
- Execute controlled database retrieval functions.

The backend will be organised into independent logical modules.

### 3.3 Data Layer

Technology: PostgreSQL and pgvector

Responsibilities:

- Store user information.
- Maintain travel records.
- Store destinations and activities.
- Maintain travel preferences.
- Store personal travel memories.
- Support structured queries and analytical operations.
- Support semantic similarity search through vector embeddings.

## 4. Backend Modules

### 4.1 Authentication Module

Responsible for user authentication, identity verification, and access control.

### 4.2 Travel Management Module

Responsible for creating, retrieving, updating, and deleting travel records.

### 4.3 Analytics Module

Responsible for generating travel statistics and aggregations using SQL queries.

### 4.4 AI Orchestration Module

Responsible for:

- Understanding user queries.
- Coordinating LLM interactions.
- Selecting appropriate backend tools.
- Retrieving relevant travel information.
- Generating contextual responses.

### 4.5 RAG Retrieval Module

Responsible for retrieving relevant personal travel memories using semantic search.

## 5. Component Communication

The React frontend communicates with FastAPI through REST APIs over HTTPS.

FastAPI handles incoming requests and invokes the relevant business service.

The backend communicates with PostgreSQL through SQLAlchemy.

AI-related requests are processed by the AI orchestration module, which interacts with an LLM provider and controlled Python tools.

The RAG retrieval module searches relevant travel memories using vector similarity.

## 6. AI Integration Architecture

The AI assistant will use a hybrid retrieval architecture.

### Structured Data Retrieval

SQL queries will be used for questions involving:

- Number of trips.
- Countries visited.
- Travel dates.
- Frequently visited destinations.
- Travel statistics.

### Semantic Data Retrieval

Vector similarity search will be used for questions involving:

- Personal travel experiences.
- Descriptions of activities.
- Travel memories.
- Contextual information stored as text.

### Response Generation

The retrieved information will be passed to the LLM to generate natural language responses.

The application will ensure that database access happens through controlled backend functions rather than unrestricted LLM-generated SQL.

## 7. Data Flow

A typical request follows these steps:

1. User submits a request through the React interface.
2. React sends an HTTP request to FastAPI.
3. FastAPI validates the request.
4. The appropriate application service is invoked.
5. The service retrieves or processes the required data.
6. For AI requests, the AI orchestration module coordinates tool calling and retrieval.
7. The response is returned through FastAPI.
8. React displays the result to the user.

## 8. Security Considerations

- User data must be isolated by user identity.
- APIs must validate incoming requests.
- Database queries must use parameterised operations.
- API credentials and LLM keys must be stored securely.
- Sensitive information must not be exposed in application logs.
- AI tools must enforce user-level access restrictions.

## 9. Deployment Architecture

The application will initially be developed and tested locally.

Docker will be used to containerise the frontend and backend.

AWS will be considered for application hosting and managed database services during deployment.

The deployment architecture will be documented in a later milestone.

## 10. Future Scalability

The modular architecture allows future enhancements such as:

- Independent scaling of AI workloads.
- Background processing for travel data ingestion.
- Caching frequently requested travel statistics.
- Asynchronous processing for document extraction.
- Integration with external travel APIs.
- Separation of services if justified by future scale.

## 11. Conclusion

The proposed architecture provides a modular and extensible foundation for building an AI-powered personal travel assistant.

It combines structured data management, conversational AI, and semantic retrieval while maintaining clear separation of application responsibilities.
