
# Database Design

## 1. Overview

TravelMate AI uses a relational database to store structured travel information, including users, trips, destinations, activities, memories, and travel preferences.

The database is designed using PostgreSQL.

The primary goals of the database design are:

- Maintain data consistency and referential integrity.
- Minimise unnecessary data duplication.
- Support one-to-many and many-to-many relationships.
- Preserve historical travel information.
- Support efficient querying and analytics.
- Provide a foundation for AI-powered travel recommendations.

## 2. Database Design Principles

The database follows these principles:

1. **Entity separation:** Each major business entity is represented by a separate table.
2. **Primary keys:** Every table has a primary key to uniquely identify its records.
3. **Foreign keys:** Relationships between tables are established using foreign keys.
4. **Normalisation:** Repeated information is separated into related tables to reduce duplication.
5. **Referential integrity:** Foreign key constraints ensure that related records reference valid entities.
6. **Historical tracking:** Travel preferences and deleted trips retain historical information where required.


## 3. Entities and Their Responsibilities

The database consists of the following entities:

| Entity | Responsibility |
|---|---|
| users | Stores user account information. |
| trips | Stores individual trips taken by users. |
| destinations | Stores destination information, such as countries or regions. |
| trip_destinations | Associates trips with destinations and supports multiple destinations per trip. |
| places | Stores specific physical locations, such as landmarks and restaurants. |
| activities | Stores individual activities performed during a trip at a particular place. |
| travel_memories | Stores travel memories, including photos, videos, and personal notes. |
| travel_preferences | Stores user preferences and maintains their history over time. |

### 3.1 Entity Identification

Each entity represents a distinct business concept.

For example:

- A user can take multiple trips.
- A trip can include multiple destinations.
- A destination can be included in multiple trips.
- A physical place can be visited multiple times.
- Each activity represents an individual experience.
- A user can save multiple memories and preferences.



## 4. Table Structures

### 4.1 Users

Stores user account information.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| user_id | BIGINT | PRIMARY KEY | Unique user identifier |
| name | VARCHAR(100) | NOT NULL | User's name |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User's email |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |
| updated_at | TIMESTAMP | NOT NULL | Last modification timestamp |

### 4.2 Trips

Stores individual trips taken by users.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| trip_id | BIGINT | PRIMARY KEY | Unique trip identifier |
| user_id | BIGINT | FOREIGN KEY, NOT NULL | References users.user_id |
| trip_name | VARCHAR(150) | NOT NULL | Name of the trip |
| start_date | DATE | NOT NULL | Trip start date |
| end_date | DATE | NOT NULL | Trip end date |
| description | TEXT | NULL | Optional trip description |
| is_deleted | BOOLEAN | NOT NULL, DEFAULT FALSE | Indicates soft deletion |
| deleted_at | TIMESTAMP | NULL | Timestamp when trip was deleted |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |
| updated_at | TIMESTAMP | NOT NULL | Last modification timestamp |

**Constraints:**

- `user_id` references `users(user_id)`.
- `end_date` must be greater than or equal to `start_date`.
- `deleted_at` must be populated when `is_deleted` is TRUE and NULL otherwise.

**Relationship:**

- One user can have multiple trips.
- Each trip belongs to exactly one user.
- Cardinality: One-to-Many (1:N).



### 4.3 Destinations

### 4.3 Destinations

**Purpose:** Stores geographical locations such as countries, states, regions and cities. Each destination can optionally have a parent destination to represent geographical hierarchy.

| Column | Data type | Constraint | Description |
|---|---|---|---|
| destination_id | BIGINT | Primary Key (PK) | Unique identifier for each destination |
| destination_name | VARCHAR(150) | NOT NULL | Name of the destination |
| destination_type | VARCHAR(50) | NOT NULL | Type of destination, such as country, state, region or city |
| parent_destination_id | BIGINT | Foreign Key (FK), NULL | References `destinations.destination_id` to represent the parent location |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |

**Design considerations:**

- `destination_id` uniquely identifies each destination.
- `parent_destination_id` is a self-referencing foreign key that establishes geographical hierarchy.
- A top-level destination, such as a country, has a `NULL` parent destination.
- A city can reference its parent country or region.
- Multiple destinations can reference the same parent destination.

**Example:**

| destination_id | destination_name | destination_type | parent_destination_id |
|---|---|---|---|
| 1 | Japan | country | NULL |
| 2 | Tokyo | city | 1 |
| 3 | Kyoto | city | 1 |

In this example, both Tokyo and Kyoto belong to Japan. This structure avoids repeating country information and allows us to represent geographical relationships.



### 4.4 Trip Destinations

Associates trips with destinations and supports multiple destinations within a trip.

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| trip_destination_id | BIGINT | PRIMARY KEY | Unique destination association identifier |
| trip_id | BIGINT | FOREIGN KEY, NOT NULL | References trips.trip_id |
| destination_id | BIGINT | FOREIGN KEY, NOT NULL | References destinations.destination_id |
| visit_sequence | INTEGER | NOT NULL | Order of destination visits within a trip |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |

**Constraints:**

- `trip_id` references `trips(trip_id)`.
- `destination_id` references `destinations(destination_id)`.
- `UNIQUE(trip_id, visit_sequence)` prevents duplicate sequence positions within a trip.
- `CHECK(visit_sequence > 0)` ensures valid sequence values.
- Duplicate `(trip_id, destination_id)` combinations are allowed to support repeated visits.

**Relationship:**

- One trip can have multiple destination associations.
- One destination can be associated with multiple trips.
- Cardinality between trips and destinations: Many-to-Many (M:N), implemented through `trip_destinations`.



### 4.5 Places

**Purpose:** Stores physical locations visited during trips, such as restaurants, monuments, museums, hotels and tourist attractions.

| Column | Data type | Constraint | Description |
|---|---|---|---|
| place_id | BIGINT | Primary Key (PK) | Unique identifier for each place |
| place_name | VARCHAR(200) | NOT NULL | Name of the place |
| destination_id | BIGINT | Foreign Key (FK), NOT NULL | References `destinations.destination_id` |
| address | TEXT | NULL | Full address of the place |
| latitude | DECIMAL(9,6) | NULL | Geographic latitude |
| longitude | DECIMAL(9,6) | NULL | Geographic longitude |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |

**Design considerations:**

- A place belongs to a destination, preferably the most specific geographical location available, such as a city.
- `destination_id` references the `destinations` table.
- A place is stored once and can be associated with multiple activities across different trips.
- Activities represent individual experiences or visits, while places represent the physical locations.
- Latitude and longitude support map-based visualisation and location-based features.

### 4.6 Activities

**Purpose:** Stores individual activities or experiences performed during a trip, such as visiting attractions, dining at restaurants, sightseeing or attending events.

| Column | Data type | Constraint | Description |
|---|---|---|---|
| activity_id | BIGINT | Primary Key (PK) | Unique identifier for each activity |
| trip_destination_id | BIGINT | Foreign Key (FK), NOT NULL | References `trip_destinations.trip_destination_id` |
| place_id | BIGINT | Foreign Key (FK), NOT NULL | References `places.place_id` |
| destination_id | BIGINT | Foreign Key (FK), NOT NULL | References the destination associated with the activity |
| activity_name | VARCHAR(200) | NOT NULL | Name of the activity |
| activity_date | DATE | NOT NULL | Date on which the activity occurred |
| description | TEXT | NULL | Additional details about the activity |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |

**Design considerations:**

- Each activity belongs to one trip destination and occurs at one physical place.
- A trip destination can have multiple activities.
- A place can be associated with multiple activities across different trips.
- `destination_id` is included to enforce consistency between the trip destination and the physical place.
- Composite foreign key constraints will ensure that the activity's trip destination and place belong to the same destination.
- The application should also validate this relationship before inserting an activity.

**Data integrity rules:**

- `(trip_destination_id, destination_id)` references the corresponding combination in `trip_destinations`.
- `(place_id, destination_id)` references the corresponding combination in `places`.

These constraints prevent an activity from linking a trip stop in one city to a place belonging to another city.


### 4.7 Travel Memories

**Purpose:** Stores personal memories associated with a trip or a specific destination stop. Memories can include written notes, photographs, videos or other travel experiences.

| Column | Data type | Constraint | Description |
|---|---|---|---|
| memory_id | BIGINT | Primary Key (PK) | Unique identifier for each memory |
| trip_id | BIGINT | Foreign Key (FK), NOT NULL | References `trips.trip_id` |
| trip_destination_id | BIGINT | Foreign Key (FK), NULL | References a specific trip destination stop |
| memory_type | VARCHAR(50) | NOT NULL | Type of memory, such as note, photo or video |
| description | TEXT | NULL | Memory description or personal notes |
| media_url | TEXT | NULL | URL or object-storage key for associated media |
| memory_date | DATE | NULL | Date associated with the memory |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |

**Design considerations:**

- Every memory must belong to a trip.
- `trip_destination_id` is optional because some memories relate to the entire trip rather than a specific destination.
- When `trip_destination_id` is populated, it must belong to the same trip referenced by `trip_id`.
- A composite foreign key on `(trip_destination_id, trip_id)` will enforce this consistency.
- Photographs and videos should be stored in object storage, such as Amazon S3. The database stores their URLs or object keys rather than the actual binary files.

**Example:**

| memory_id | trip_id | trip_destination_id | description |
|---|---:|---:|---|
| 501 | 10 | NULL | Our unforgettable Japan trip |
| 502 | 10 | 101 | Visiting Tokyo Tower |
| 503 | 10 | 102 | Exploring Kyoto temples |

### 4.8 Travel Preferences

**Purpose:** Stores user travel preferences, such as accommodation type, preferred activities, budget range, travel style and food preferences.

| Column | Data type | Constraint | Description |
|---|---|---|---|
| preference_id | BIGINT | Primary Key (PK) | Unique identifier for each preference record |
| user_id | BIGINT | Foreign Key (FK), NOT NULL | References `users.user_id` |
| preference_category | VARCHAR(100) | NOT NULL | Category of preference, such as accommodation or travel style |
| preference_value | VARCHAR(255) | NOT NULL | Preference value |
| valid_from | TIMESTAMP | NOT NULL | Date and time from which the preference is valid |
| valid_to | TIMESTAMP | NULL | Date and time until which the preference is valid; NULL indicates the current preference |
| created_at | TIMESTAMP | NOT NULL | Record creation timestamp |

**Design considerations:**

- Each user can have multiple travel preferences.
- Preference history is maintained using the Slowly Changing Dimension Type 2 (SCD Type 2) approach.
- When a preference changes, the previous record is retained and its `valid_to` is updated. A new record is inserted with the new value.
- `valid_to = NULL` identifies a currently active preference.
- For single-valued preference categories, overlapping validity periods must not be allowed for the same user.
- For multi-valued categories, multiple active preferences may be allowed. For example, a user can prefer both hiking and photography.
- PostgreSQL exclusion constraints can enforce non-overlapping validity periods for single-valued categories.

**Example:**

| preference_id | user_id | preference_category | preference_value | valid_from | valid_to |
|---:|---:|---|---|---|---|
| 1 | 10 | Accommodation | Luxury hotels | 2026-01-01 | 2026-06-01 |
| 2 | 10 | Accommodation | Boutique hotels | 2026-06-01 | NULL |
| 3 | 10 | Activity | Hiking | 2026-01-01 | NULL |
| 4 | 10 | Activity | Photography | 2026-01-01 | NULL |


## 5. Relationships and Cardinality

The database uses primary keys and foreign keys to establish relationships between entities and maintain referential integrity.

| Relationship | Cardinality | Explanation |
|---|---|---|
| Users → Trips | One-to-Many (1:N) | One user can create multiple trips. Each trip belongs to one user. |
| Trips → Trip Destinations | One-to-Many (1:N) | One trip can contain multiple destination stops. |
| Destinations → Trip Destinations | One-to-Many (1:N) | A destination can appear in multiple trip itineraries. |
| Destinations → Destinations | One-to-Many (1:N) | A parent destination, such as a country, can have multiple child destinations, such as cities. |
| Destinations → Places | One-to-Many (1:N) | One destination can contain multiple physical places. |
| Trip Destinations → Activities | One-to-Many (1:N) | One destination stop in a trip can contain multiple activities. |
| Places → Activities | One-to-Many (1:N) | One physical place can be associated with multiple activities across trips. |
| Trips → Travel Memories | One-to-Many (1:N) | One trip can contain multiple memories. |
| Trip Destinations → Travel Memories | One-to-Many (1:N), optional on memory side | A memory may reference a specific destination stop or remain associated only with the trip. |
| Users → Travel Preferences | One-to-Many (1:N) | One user can have multiple preference records, including historical records. |

## 6. Database Integrity Constraints

The following constraints will be implemented to maintain data consistency.

### 6.1 Primary Key Constraints

- Every table has a primary key that uniquely identifies each record.
- Primary keys must not contain NULL values.
- Surrogate keys are used to provide stable identifiers for records.

### 6.2 Foreign Key Constraints

- `trips.user_id` references `users.user_id`.
- `trip_destinations.trip_id` references `trips.trip_id`.
- `trip_destinations.destination_id` references `destinations.destination_id`.
- `destinations.parent_destination_id` references `destinations.destination_id`.
- `places.destination_id` references `destinations.destination_id`.
- `activities.trip_destination_id` references `trip_destinations.trip_destination_id`.
- `activities.place_id` references `places.place_id`.
- `activities.destination_id` references `destinations.destination_id`.
- `travel_memories.trip_id` references `trips.trip_id`.
- `travel_memories.trip_destination_id` references `trip_destinations.trip_destination_id`.
- `travel_preferences.user_id` references `users.user_id`.

### 6.3 Composite Foreign Key Constraints

Some relationships require more than checking whether an individual referenced record exists. They must also ensure that related records belong together.

**Activities:**

- Add a UNIQUE constraint on `(trip_destination_id, destination_id)` in `trip_destinations`.
- Add a UNIQUE constraint on `(place_id, destination_id)` in `places`.
- In `activities`, enforce the composite foreign keys:
  - `(trip_destination_id, destination_id)` references `trip_destinations(trip_destination_id, destination_id)`.
  - `(place_id, destination_id)` references `places(place_id, destination_id)`.

These constraints ensure that an activity's physical place belongs to the same destination as its trip stop.

**Travel Memories:**

- Add a UNIQUE constraint on `(trip_destination_id, trip_id)` in `trip_destinations`.
- In `travel_memories`, enforce the composite foreign key `(trip_destination_id, trip_id)` referencing `trip_destinations(trip_destination_id, trip_id)`.

This ensures that a destination-level memory references a destination stop belonging to the same trip. The nullable `trip_destination_id` allows trip-level memories.

### 6.4 Unique Constraints

- `users.email` must be unique.
- Destination names must be unique within their parent geographical location.
- A composite unique constraint on `(destination_name, parent_destination_id)` prevents duplicate child destinations under the same parent.
- A partial unique index on `destination_name` for records where `parent_destination_id IS NULL` prevents duplicate top-level destinations.
- `(trip_id, visit_sequence)` must be unique in `trip_destinations`.
- Additional composite unique constraints are required as described above.

### 6.5 Check Constraints

- `trips.end_date` must be greater than or equal to `trips.start_date`.
- `trip_destinations.visit_sequence` must be greater than zero.
- A non-deleted trip must have `deleted_at = NULL`.
- A deleted trip must have a populated `deleted_at`.
- `travel_preferences.valid_to` must be greater than `valid_from` when `valid_to` is populated.

### 6.6 Historical Data and Deletion

- Trips use soft deletion to preserve historical information.
- Deleted trips are excluded from normal user-facing queries by default.
- Related activities and memories are retained unless a separate retention policy is defined.
- Travel preferences retain historical versions using SCD Type 2.
- Single-valued preference categories must not have overlapping validity periods for the same user.

### 6.7 Data Validation

Application-level validation will complement database constraints.

Examples include:
- Ensuring that a place belongs to the destination selected for an activity.
- Ensuring that a memory's destination stop belongs to its associated trip.
- Preventing invalid geographical hierarchies.
- Validating preference categories and their single-value or multi-value behaviour.