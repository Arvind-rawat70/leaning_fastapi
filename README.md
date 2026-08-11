# Patient Management System API

A simple REST API built with **FastAPI** to manage patient health records, including automatic BMI calculation and health verdict classification.

## 🚀 Progress So Far

### Core Setup
- Initialized a FastAPI app with basic routing.
- Using a local `data.json` file as a lightweight data store (no database yet).
- Helper functions `load_data()` and `save_data()` to read/write patient records.

### Data Model
- Built a `PatientData` model using **Pydantic** with field validation:
  - `id`, `name`, `city`, `age` (0–120), `gender` (Male/Female/others)
  - `height` (meters) and `weight` (kg), both required to be greater than 0
- Added **computed fields**:
  - `bmi` — automatically calculated from height and weight
  - `verdict` — automatically classifies BMI into Underweight / Normal / Overweight / Obese

### Endpoints Implemented
| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check / welcome message |
| `GET` | `/about` | Describes the API's purpose |
| `GET` | `/view` | Returns all patient records |
| `GET` | `/patient/{patient_id}` | Fetch a single patient by ID (404 if not found) |
| `GET` | `/sort` | Sort patients by `height`, `weight`, or `bmi`, ascending or descending |
| `POST` | `/create` | Create a new patient record (rejects duplicate IDs, returns 201 on success) |

### Validation & Error Handling
- Duplicate patient ID check on creation.
- Query parameter validation for `/sort` (valid fields and order only).
- Proper `HTTPException` responses (400, 404) for invalid input or missing records.

## 🛠️ Tech Stack
- **FastAPI** — web framework
- **Pydantic** — data validation and computed fields
- **JSON file** — temporary data persistence

## 📌 Next Steps (Suggested)
- [ ] Add `PUT`/`PATCH` endpoint to update existing patient records
- [ ] Add `DELETE` endpoint to remove a patient
- [ ] Move from `data.json` to a proper database (e.g., SQLite/PostgreSQL)
- [ ] Add pagination to `/view`
- [ ] Add unit tests
- [ ] Add API documentation examples via `Config`/`schema_extra`

## ▶️ Running the App
```bash
uvicorn main:app --reload
```
Then visit `http://127.0.0.1:8000/docs` for interactive Swagger UI.