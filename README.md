# Patient Management System API

A simple REST API built with **FastAPI** to manage patient health records, including automatic BMI calculation and health verdict classification.

This project doubles as a hands-on intro to **CRUD** (Create, Read, Update, Delete) — the four basic operations almost every API needs to perform on stored data. Each letter of CRUD maps to an HTTP method and an endpoint below.

## 🧠 CRUD Basics in FastAPI

| CRUD Operation | HTTP Method | What it means | Where it lives here |
|-----------------|-------------|----------------|----------------------|
| **C**reate | `POST` | Add a brand-new record | `POST /create` |
| **R**ead | `GET` | Fetch existing record(s) without changing them | `GET /view`, `GET /patient/{id}` |
| **U**pdate | `PUT` | Modify fields on an existing record | `PUT /edit/{id}` |
| **D**elete | `DELETE` | Remove a record | `DELETE /delete/{id}` |

A few FastAPI concepts that make this work:
- **Path parameters** (`{patient_id}`) — part of the URL itself, used to target *one specific* record. FastAPI extracts these automatically via `Path(...)`.
- **Query parameters** (`?sort_by=bmi&order=asc`) — optional extras appended to the URL, handled via `Query(...)`, used for things like filtering and sorting.
- **Request body** — for `POST`/`PUT`, the data being created or changed is sent as JSON in the body, and Pydantic automatically parses + validates it into a model instance.
- **Pydantic models** — define the *shape* of valid data. FastAPI uses them to validate incoming requests and generate interactive docs automatically.

## 🚀 Progress So Far

### Core Setup
- Initialized a FastAPI app with basic routing.
- Using a local `data.json` file as a lightweight data store (no database yet).
- Helper functions `load_data()` and `save_data()` to read/write patient records.
- Helper function `find_patient_index()` to locate a patient's position in the list by ID (since `data.json` stores a *list* of records, not a dict keyed by ID).

### Data Model
- Built a `PatientData` model using **Pydantic** for full records (used on create/read):
  - `id`, `name`, `city`, `age` (0–120), `gender` (Male/Female/others)
  - `height` (meters) and `weight` (kg), both required to be greater than 0
- Built a separate `PatientUpdate` model where every field is **optional**, so `PUT` requests only need to send the fields that are actually changing.
- Added **computed fields** on `PatientData`:
  - `bmi` — automatically calculated from height and weight
  - `verdict` — automatically classifies BMI into Underweight / Normal / Overweight / Obese
  - These recompute automatically whenever a record is created *or* updated, since updates are re-validated through the full `PatientData` model before saving.

### Endpoints Implemented
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check / welcome message |
| `GET` | `/about` | Describes the API's purpose |
| `GET` | `/view` | Returns all patient records |
| `GET` | `/patient/{patient_id}` | Fetch a single patient by ID (404 if not found) |
| `GET` | `/sort` | Sort patients by `height`, `weight`, or `bmi`, ascending or descending |
| `POST` | `/create` | Create a new patient record (rejects duplicate IDs, returns 201 on success) |
| `PUT` | `/edit/{patient_id}` | Update one or more fields on an existing patient (404 if not found) |
| `DELETE` | `/delete/{patient_id}` | Remove a patient record (404 if not found) |

### Validation & Error Handling
- Duplicate patient ID check on creation.
- Missing-record check (`404`) on read, update, and delete.
- Query parameter validation for `/sort` (valid fields and order only).
- Partial updates only overwrite the fields actually sent in the request body (`exclude_unset=True`), so you don't have to resend the whole patient object just to change one field.
- Proper `HTTPException` responses (400, 404) for invalid input or missing records.

## 🛠️ Tech Stack
- **FastAPI** — web framework
- **Pydantic** — data validation and computed fields
- **JSON file** — temporary data persistence

## 📌 Next Steps (Suggested)
- [ ] Move from `data.json` to a proper database (e.g., SQLite/PostgreSQL)
- [ ] Add pagination to `/view`
- [ ] Add unit tests for each CRUD endpoint
- [ ] Add API documentation examples via `Config`/`schema_extra`
- [ ] Add authentication so patients can only be edited/deleted by authorized users

## ▶️ Running the App
```bash
uvicorn main:app --reload
```
Then visit `http://127.0.0.1:8000/docs` for interactive Swagger UI — you can try every CRUD operation above directly from the browser.
