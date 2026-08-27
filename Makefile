.PHONY: up down logs test api admin auth
up:
	docker compose up --build
down:
	docker compose down
logs:
	docker compose logs -f
test:
	cd backend && python -m pytest
api:
	cd backend && uvicorn app.main:app --reload
admin:
	cd admin && npm run dev
auth:
	cd auth && npm run dev
