# ADR-002: Relational Database Design

## Status
Accepted

## Date
2026-12-17

## Context

The TravelMate AI application needs a structured database to store user profiles, trips, destinations, places, activities, travel memories and user preferences.

The database must support:

- Relationships between users and their trips.
- Multiple destinations within a trip, including repeated visits.
- Activities associated with specific destination stops and physical places.
- Memories associated with an entire trip or a specific destination stop.
- Historical tracking of changing user preferences.
- Data consistency and referential integrity.
- Future analytics and AI-powered travel recommendations.

## Decision

PostgreSQL will be used as the primary relational database.

The database will follow a normalised relational design with separate tables for distinct entities.

The following design decisions have been made:

### 1. Relational Database

PostgreSQL was selected to support structured data, relational constraints, transactions, joins and analytical queries.

### 2. Surrogate Primary Keys

Surrogate primary keys using BIGINT identifiers will be used for the main entities.

This provides stable identifiers independent of business attributes such as email addresses or destination names.

### 3. Junction Table for Trips and Destinations

A separate `trip_destinations` table will represent the relationship between trips and destinations.

A trip can contain multiple destination stops, and a destination can appear in multiple trips.

A surrogate primary key, `trip_destination_id`, allows the same destination to appear multiple times within a trip.

The `visit_sequence` column records the order of destination stops.

### 4. Geographical Hierarchy

The `destinations` table will use a self-referencing foreign key, `parent_destination_id`, to represent geographical hierarchy.

For example, Tokyo and Kyoto can reference Japan as their parent destination.

### 5. Separate Places and Activities

Physical locations will be stored in the `places` table.

Individual experiences or visits will be stored in the `activities` table.

This avoids duplicating physical place information when the same location is visited multiple times.

### 6. Historical Preference Tracking

Travel preferences will use the Slowly Changing Dimension Type 2 (SCD Type 2) approach.

Previous preference records will be retained when a user's preferences change.

`valid_from` and `valid_to` columns will track the validity period of each preference.

### 7. Soft Deletion of Trips

Trips will use soft deletion through `is_deleted` and `deleted_at` columns.

This preserves historical records and prevents accidental loss of related information.

### 8. Database-Level Integrity

Primary keys, foreign keys, unique constraints, check constraints and composite foreign keys will be used to maintain data consistency.

Application-level validation will complement database constraints.

## Alternatives Considered

### NoSQL Database

A document database could provide flexible storage for nested travel information.

However, the application requires structured relationships, referential integrity and relational queries across multiple entities.

A relational database is therefore preferred for the initial implementation.

### Single Large Table

Storing trips, destinations, activities and memories in a single table would simplify some initial operations.

However, this would introduce data duplication, update anomalies and difficulties maintaining relationships.

Separate relational tables were selected instead.

### Composite Primary Keys

Composite primary keys were considered for the trip-destination relationship.

However, using `(trip_id, destination_id)` would prevent the same destination from appearing multiple times in a trip.

A surrogate primary key was selected to support repeated destination visits.

## Consequences

### Positive Consequences

- Clear separation of business entities.
- Reduced data duplication.
- Strong referential integrity.
- Support for repeated destination visits.
- Historical preference tracking.
- Better support for analytical queries.
- A scalable foundation for future AI capabilities.

### Trade-offs and Limitations

- More tables and relationships increase initial design complexity.
- Composite foreign keys require additional constraints.
- Historical preference tracking requires more complex queries.
- Soft deletion requires application queries to filter deleted trips.
- The geographical hierarchy may require further extensions as the application evolves.

## Future Considerations

- Implement the schema using SQLAlchemy and PostgreSQL.
- Evaluate indexing strategies based on query patterns.
- Add pgvector for semantic retrieval of travel memories.
- Evaluate partitioning if travel activity data grows significantly.
- Implement database migrations using Alembic.
- Define user-level data isolation and access-control policies.