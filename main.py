from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import triage, doctor, auth
from database import db

app = FastAPI(title="Healthcare Decision Support System API")

# Configure CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(triage.router, prefix="/api/triage", tags=["Triage"])
app.include_router(doctor.router, prefix="/api/doctor", tags=["Doctor DSS"])

@app.get("/")
def read_root():
    return {"message": "Healthcare DSS API is running"}
