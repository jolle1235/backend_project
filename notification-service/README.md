# 📝 Quick Resume of Design Choices

## 1. FastAPI (framework)

- Lightweight, async, and fast to prototype.
- Auto-validates input with Pydantic.
- Auto-generates Swagger/OpenAPI docs.
- Perfect for small, API-focused microservices.

## 2. `models.py` (Data models)

- Uses **Pydantic BaseModel** → guarantees request data is valid (types, required fields).
- `Field(..., description=...)` → improves API docs and clarity.
- Separate response model (`HealthResponse`) → makes API responses consistent and typed.

## 3. `services.py` (Business logic)

- **Enum `NotificationChannel`** → avoids typos, centralizes supported channels.
- **BaseNotifier class** → defines a common interface (`send()` method).
- **Console/Email/SMSNotifier** → implements strategy pattern (swappable handlers).
- **NotificationService** → acts as dispatcher, keeps API layer clean and reusable.
- **Logging instead of print** → production-ready (logs can be collected in Docker/Kubernetes).

## 4. `main.py` (API endpoints)

- `/health` → simple health check, required for Kubernetes liveness/readiness probes.
- `/notify` → main endpoint, accepts structured input via `NotificationRequest`.
- Returns **202 Accepted** → correct HTTP status for async-style processing.
- Exception handling → avoids raw stack traces, provides clean error messages.

## 5. Architecture principles

- **Separation of concerns** → models, services, and API split into their own files.
- **Extensible** → adding a new notification type = just add a new notifier + register it.
- **Microservice-ready** → lightweight, stateless, runs in Docker easily.

---

👉 **In short:**

- **FastAPI** = speed + validation + docs
- **Pydantic models** = safe, typed input/output
- **Service layer with notifiers** = clean, extensible design
- **Logging + health checks** = production- and Kubernetes-friendly
