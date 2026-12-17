
erDiagram
    USERS ||--o{ TRIPS : owns
    TRIPS ||--o{ TRIP_DESTINATIONS : includes
    DESTINATIONS ||--o{ TRIP_DESTINATIONS : selected_as
    DESTINATIONS o|--o{ DESTINATIONS : parent_of
    DESTINATIONS ||--o{ PLACES : contains
    TRIP_DESTINATIONS ||--o{ ACTIVITIES : contains
    PLACES ||--o{ ACTIVITIES : occurs_at
    TRIPS ||--o{ TRAVEL_MEMORIES : has
    TRIP_DESTINATIONS o|--o{ TRAVEL_MEMORIES : relates_to
    USERS ||--o{ TRAVEL_PREFERENCES : has

    USERS {
        bigint user_id PK
        varchar name
        varchar email UK
        timestamp created_at
        timestamp updated_at
    }

    TRIPS {
        bigint trip_id PK
        bigint user_id FK
        varchar trip_name
        date start_date
        date end_date
        boolean is_deleted
        timestamp deleted_at
    }

    DESTINATIONS {
        bigint destination_id PK
        varchar destination_name
        varchar destination_type
        bigint parent_destination_id FK
    }

    TRIP_DESTINATIONS {
        bigint trip_destination_id PK
        bigint trip_id FK
        bigint destination_id FK
        integer visit_sequence
    }

    PLACES {
        bigint place_id PK
        varchar place_name
        bigint destination_id FK
        text address
        decimal latitude
        decimal longitude
    }

    ACTIVITIES {
        bigint activity_id PK
        bigint trip_destination_id FK
        bigint place_id FK
        bigint destination_id FK
        varchar activity_name
        date activity_date
    }

    TRAVEL_MEMORIES {
        bigint memory_id PK
        bigint trip_id FK
        bigint trip_destination_id FK
        varchar memory_type
        text description
        text media_url
    }

    TRAVEL_PREFERENCES {
        bigint preference_id PK
        bigint user_id FK
        varchar preference_category
        varchar preference_value
        timestamp valid_from
        timestamp valid_to
    }
