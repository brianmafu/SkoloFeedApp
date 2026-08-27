# SkoloFeed

SkoloFeed is a safe, school-approved short-form feed for South African primary-school communities. This monorepo turns the supplied product reference into a Flutter family app, a React moderation/onboarding dashboard, a FastAPI domain API with Pydantic contracts, and a Node.js Auth0 gateway.

## What is included

- `mobile/` — Flutter Material 3 app with three-step onboarding, categories, responsive feed cards, important notices, offline demo fallback, and live API loading.
- `admin/` — responsive React + TypeScript dashboard for moderation, school onboarding status, and community metrics.
- `backend/` — FastAPI, SQLAlchemy, PostgreSQL/SQLite support, Pydantic request/response models, seed data, OpenAPI docs, pagination, moderation, and dashboard APIs.
- `auth/` — Node.js/Express Auth0 integration with RS256 validation, public client configuration, profile claims, and permission checks.
- `docs/architecture.md` — Mermaid system, sequence, and entity diagrams.
- `docker-compose.yml` — PostgreSQL plus all four runnable services.

## Run everything

Requirements: Docker with Compose v2.

```bash
cp .env.example .env
docker compose up --build
```

Then open:

- Flutter web preview: http://localhost:8080
- Admin dashboard: http://localhost:3000
- FastAPI Swagger: http://localhost:8000/docs
- Auth health/config: http://localhost:4000/health and http://localhost:4000/auth/config

The stack starts in development mode without Auth0 credentials, so it is immediately explorable. It seeds Lakeview Primary and sample content on first boot. Configure Auth0 before deploying.

## Auth0 setup

1. Create an Auth0 API with identifier matching `AUTH0_AUDIENCE` and RS256 signing.
2. Create a Regular Web Application for the admin dashboard and a Native Application for Flutter.
3. Enable RBAC and “Add Permissions in the Access Token” on the API.
4. Define `admin:all` and `content:moderate` permissions and assign them to moderator roles.
5. Add local callback/logout/web-origin URLs for ports `3000` and `8080`.
6. Fill `.env`, set `ENVIRONMENT=production` and `NODE_ENV=production`, then rebuild.

Auth0 Universal Login is the intended login UI. Secrets belong only in the Node service/environment and must never be compiled into Flutter or React.

## API overview

| Method | Endpoint | Purpose | Access |
|---|---|---|---|
| `POST` | `/api/v1/schools/onboard` | Register a school | Public intake |
| `GET` | `/api/v1/schools` | List onboarded schools | Admin |
| `PATCH` | `/api/v1/schools/{id}` | Approve/suspend a school | Admin |
| `GET` | `/api/v1/posts?status=published` | Read the family feed | Public |
| `POST` | `/api/v1/posts` | Submit content | Admin |
| `PATCH` | `/api/v1/posts/{id}/moderate` | Approve/reject content | Moderator |
| `GET` | `/api/v1/dashboard/stats` | Dashboard KPIs | Admin |

FastAPI generates exact schemas and interactive calls at `/docs` and `/openapi.json`.

## Local development without Docker

Backend:

```bash
cd backend
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Admin and auth (in separate terminals):

```bash
cd admin && npm install && npm run dev
cd auth && npm install && npm run dev
```

Flutter (requires the Flutter SDK):

```bash
cd mobile
flutter create --platforms android,ios,web .
flutter pub get
flutter run --dart-define=API_BASE_URL=http://localhost:8000/api/v1
```

For an Android emulator, use `http://10.0.2.2:8000/api/v1` as the API URL.

## Verification

```bash
cd backend && pytest
cd admin && npm run build
cd mobile && flutter test
docker compose config
```

The design uses code-native icons and shapes rather than embedding the supplied screenshot. That keeps it crisp, responsive, accessible, and separate from the social-media chrome around the product reference.

See [architecture and data-flow diagrams](docs/architecture.md) for deployment boundaries and the content approval lifecycle.
