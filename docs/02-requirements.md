
# Software Requirements Specification (SRS)

## 1. Introduction

### 1.1 Purpose

This document defines the functional and non-functional requirements of the AI-Powered Travel Log application.

It establishes the expected system behaviour, constraints, and acceptance criteria that will guide the design and implementation of the application.

### 1.2 Scope

The application will provide a centralised platform for managing personal travel history and interacting with historical travel data through an AI-powered assistant.

The system will support travel record management, historical data retrieval, travel analytics, and personalised destination recommendations.

### 1.3 Intended Audience

- Developers responsible for building the application.
- Users who want to manage and explore their travel history.
- Technical reviewers evaluating the application's architecture and implementation.

## 2. Functional Requirements

Functional requirements define the operations and capabilities the application must provide.

### 2.1 Travel Management

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The system shall allow users to create a travel record. | High |
| FR-02 | The system shall allow users to update existing travel records. | High |
| FR-03 | The system shall allow users to delete travel records. | High |
| FR-04 | The system shall store trip dates, destinations, and descriptions. | High |
| FR-05 | The system shall allow users to record multiple destinations within a trip. | High |
| FR-06 | The system shall allow users to record activities and personal memories. | Medium |

### 2.2 Travel History Exploration

| ID | Requirement | Priority |
|---|---|---|
| FR-07 | Users shall be able to view their historical trips. | High |
| FR-08 | Users shall be able to filter trips by destination and date. | Medium |
| FR-09 | Users shall be able to view visited countries and cities. | High |
| FR-10 | The system shall provide a geographical visualisation of visited destinations. | Medium |

### 2.3 AI-Powered Assistant

| ID | Requirement | Priority |
|---|---|---|
| FR-11 | Users shall be able to ask questions about their travel history using natural language. | High |
| FR-12 | The AI assistant shall retrieve relevant information from stored travel records. | High |
| FR-13 | The assistant shall answer questions involving travel dates, destinations, and trip details. | High |
| FR-14 | The assistant shall support contextual follow-up questions within a conversation. | Medium |
| FR-15 | The assistant shall indicate when the requested information is unavailable. | High |

### 2.4 Personalised Recommendations

| ID | Requirement | Priority |
|---|---|---|
| FR-16 | The system shall generate destination recommendations based on user preferences. | High |
| FR-17 | The recommendation engine shall consider previously visited destinations. | High |
| FR-18 | Users shall be able to specify travel preferences such as budget and travel interests. | Medium |
| FR-19 | The system shall explain why a destination is recommended. | Medium |

### 2.5 Travel Analytics

| ID | Requirement | Priority |
|---|---|---|
| FR-20 | The system shall calculate the total number of recorded trips. | Medium |
| FR-21 | The system shall calculate the number of unique countries visited. | Medium |
| FR-22 | The system shall provide travel frequency insights by year. | Medium |
| FR-23 | The system shall identify frequently visited destinations. | Medium |

## 3. Non-Functional Requirements

Non-functional requirements define the quality attributes and operational expectations of the system.

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Performance | Standard API requests should return responses within an acceptable response time under normal load. |
| NFR-02 | Security | Users must only access their own travel records. |
| NFR-03 | Data Integrity | The system must validate incoming data before storing it. |
| NFR-04 | Reliability | The application must handle failures gracefully and avoid unintended data loss. |
| NFR-05 | Scalability | The architecture should support increasing users and travel records. |
| NFR-06 | Maintainability | The backend should follow modular architecture and separation of concerns. |
| NFR-07 | Availability | The deployed application should remain accessible under normal operating conditions. |
| NFR-08 | AI Accuracy | AI responses about historical trips must be grounded in retrieved travel records. |
| NFR-09 | Privacy | Personal travel information must be protected during storage and processing. |
| NFR-10 | Observability | Application errors and important operational events should be logged. |

## 4. User Stories

User stories describe application functionality from the perspective of the end user.

### US-01: Add a Trip

As a traveller, I want to record a trip with its dates and destinations so that I can maintain a history of my journeys.

### US-02: Explore Travel History

As a traveller, I want to view my previous trips so that I can easily recall where I have travelled.

### US-03: Ask Questions About Past Trips

As a traveller, I want to ask questions using natural language so that I can retrieve information without manually searching through travel records.

### US-04: Receive Personalised Recommendations

As a traveller, I want destination recommendations based on my preferences and travel history so that I can discover places suited to my interests.

### US-05: Explore Travel Analytics

As a traveller, I want to understand my travel patterns so that I can analyse my travel activities over time.

## 5. System Constraints and Assumptions

### Constraints

- The backend will be developed using Python and FastAPI.
- PostgreSQL will be used as the primary relational database.
- The frontend will be developed using React and TypeScript.
- AI capabilities will depend on an external or hosted language model.
- Internet connectivity will be required for AI-powered features and external travel services.

### Assumptions

- Users will initially enter their travel history manually.
- Each trip can contain multiple destinations.
- Travel records will be associated with an individual user.
- Recommendations will use recorded travel history and explicitly provided preferences.
- AI responses will depend on the quality and completeness of available information.

## 6. Acceptance Criteria

The initial MVP will be considered successful when:

- Users can create and retrieve travel records.
- Users can update and delete their travel records.
- Users can maintain multiple destinations within a trip.
- Users can explore their travel history.
- Users can ask natural language questions about their trips.
- The AI assistant can retrieve relevant structured travel data.
- Users can receive recommendations based on their travel preferences.
- The system prevents unauthorised access to travel records.
- The application handles invalid inputs and errors appropriately.

## 7. Out of Scope for MVP

The following capabilities are excluded from the initial release:

- Automatic extraction of travel history from emails.
- Integration with airline and hotel booking platforms.
- Automatic expense tracking.
- Real-time flight and hotel booking.
- Advanced machine learning recommendation models.
- Social sharing of travel histories.

These capabilities may be considered in future releases.
