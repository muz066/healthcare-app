from pydantic import BaseModel, EmailStr
from typing import Optional, List

class UserAuth(BaseModel):
    email: EmailStr
    password: str

class UserProfile(BaseModel):
    id: str
    email: str
    role: str # 'doctor' or 'admin'

class Vitals(BaseModel):
    bp: str  # e.g., "120/80"
    heart_rate: int
    sugar_level: float

class PatientTriageInput(BaseModel):
    name: str
    age: int
    gender: str
    symptoms: str
    vitals: Vitals
    medical_history: Optional[str] = None

class PatientRecord(PatientTriageInput):
    id: str
    predicted_disease: str
    risk_level: str
    department: str
    explanation: str
    medication_history: Optional[List[str]] = []
    treatment_duration_days: Optional[int] = 0
    outcome_effective: Optional[bool] = None

class DoctorAnalysisRequest(BaseModel):
    patient_id: str
    medication: str
    treatment_duration_days: int

class EffectivenessFeedback(BaseModel):
    patient_id: str
    medication: str
    is_effective: bool
