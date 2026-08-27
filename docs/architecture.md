# SkoloFeed architecture

## System context

```mermaid
flowchart LR
  Parent[Parent / learner] --> Flutter[Flutter mobile app]
  SchoolAdmin[School staff] --> Admin[React admin dashboard]
  Moderator[SkoloFeed moderator] --> Admin
  Flutter --> Auth[Node.js Auth0 gateway]
  Admin --> Auth
  Flutter --> API[FastAPI service]
  Admin --> API
  Auth --> Auth0[Auth0 Universal Login]
  API --> DB[(PostgreSQL)]
  API --> Push[Push provider - future]
```

## Content approval sequence

```mermaid
sequenceDiagram
  actor Staff as School administrator
  participant UI as React dashboard
  participant Auth as Auth0 gateway
  participant API as FastAPI
  participant DB as PostgreSQL
  actor Parent
  Staff->>Auth: Sign in with Universal Login
  Auth-->>Staff: RS256 access token
  Staff->>UI: Create announcement
  UI->>API: POST /posts (Bearer token)
  API->>DB: Save with pending status
  Staff->>UI: Review and approve
  UI->>API: PATCH /posts/{id}/moderate
  API->>DB: Mark published
  Parent->>API: GET /posts?status=published
  API-->>Parent: School-approved feed
```

## Data model

```mermaid
erDiagram
  SCHOOL ||--o{ POST : publishes
  SCHOOL {
    uuid id PK
    string emis_number UK
    string name
    string province
    string city
    string contact_email
    enum status
    int learner_count
  }
  POST {
    uuid id PK
    uuid school_id FK
    string title
    text body
    string category
    enum status
    boolean is_urgent
    int likes
    int comments
    datetime published_at
  }
```

## Security boundary

Auth0 issues RS256 access tokens for the configured API audience. Both the Node gateway and FastAPI independently validate issuer, audience, signature, and permissions. Development mode permits token-free local exploration only when no Auth0 domain is configured; production must set `AUTH0_DOMAIN`, `AUTH0_AUDIENCE`, and Auth0 RBAC permissions.
