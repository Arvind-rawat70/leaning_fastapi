from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from typing import Annotated, Literal
import json

app = FastAPI()


class PatientData(BaseModel):
    id: Annotated[str, Field(..., description="Patient ID", example="P001")]
    name: Annotated[str, Field(..., description="Patient Name")]
    city: Annotated[str, Field(..., description="Patient City")]
    age: Annotated[int, Field(..., gt=0, lt=120, description="Patient Age")]
    gender: Annotated[Literal["Male", "Female", "others"], Field(..., description="Patient Gender")]
    height: Annotated[float, Field(..., gt=0, description="Patient Height")]
    weight: Annotated[float, Field(..., gt=0, description="Patient Weight")]
    bmi: Annotated[float, Field(..., description="Patient BMI")]
    verdict: Annotated[list[str], Field(..., description="Patient Verdict")]

    @field_validator("age")
    @classmethod
    def age_validator(cls, v):
        if v < 0 or v > 120:
            raise ValueError("Age must be between 0 and 120")
        return v


def load_data():
    try:
        with open("data.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def save_data(data):
    with open("data.json", "w") as f:
        json.dump(data, f)
    return data


@app.get("/")
def hello():
    return {
        "message": "Patient management system API"
    }


@app.get("/about")
def about():
    return {
        "message": "Patient management system API used to manage patient records"
    }


@app.get("/view")
def view():
    return load_data()


@app.get("/patient/{patient_id}")
def view_patient(
    patient_id: str = Path(
        ...,
        description="The ID of the patient to retrieve"
    )
):
    data = load_data()

    for patient in data.values():
        if patient["id"] == patient_id:
            return patient

    raise HTTPException(
        status_code=404,
        detail="Patient not found"
    )


@app.get("/sort")
def sort_patients(
    sort_by: str = Query(
        ...,
        description="Sort based on height, weight or BMI"
    ),
    order: str = Query(
        "asc",
        description="Sort in ascending or descending order"
    )
):
    data = load_data()

    valid_fields = ["height", "weight", "bmi"]

    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort field. Valid fields are: {', '.join(valid_fields)}"
        )

    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid order. Valid orders are: asc, desc"
        )

    sort_order = False if order == "asc" else True

    sorted_data = sorted(
        data.values(),
        key=lambda x: x[sort_by],
        reverse=sort_order
    )

    return sorted_data


@app.post("/create", status_code=201)
def create_patient(patient: PatientData):
    data = load_data()

    if patient.id in data:
        raise HTTPException(
            status_code=400,
            detail=f"Patient with ID {patient.id} already exists"
        )

    data[patient.id] = patient.model_dump()
    save_data(data)

    return JSONResponse(
        status_code=201,
        content={"message": "Patient created successfully", "patient": patient.model_dump()}
    )
