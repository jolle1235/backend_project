Auth Service (.NET 8)

Purpose

- Handle user registration, login, and JWT token issuance/validation.

Endpoints

- GET /health → { status: "ok" }
- POST /register { username, password } → 201
- POST /login { username, password } → { token }
- POST /validate { token } → { valid, username }

Local Run

1. dotnet build
2. dotnet run

Docker

1. docker build -t auth-service .
2. docker run -p 8080:8080 -e ASPNETCORE_ENVIRONMENT=Production auth-service

Config

- appsettings.json → Jwt.Secret, Jwt.Issuer, Jwt.Audience
- Override via environment variables: Jwt**Secret, Jwt**Issuer, Jwt\_\_Audience

Notes

- In-memory users; not persisted. Swap to real DB later.
- Tokens expire in 1 hour.
