<<<<<<< HEAD
# healthcare-app
=======
# AI-Powered Healthcare Decision Support System

A full-stack application built for a 30-hour hackathon, featuring two phases:
1. **Patient Triage System**
2. **Doctor Decision Support System (DSS)**

## Tech Stack
- **Frontend**: React (Vite), Vanilla CSS (Premium Glassmorphism Design), Lucide Icons
- **Backend**: FastAPI, Pydantic, Uvicorn
- **Machine Learning**: Scikit-Learn (RandomForest), Sentence-Transformers (all-MiniLM-L6-v2)
- **Database**: MongoDB

## Features
- **Phase 1**: NLP-based triage predicting disease, risk level, and department based on symptoms and vitals.
- **Phase 2**: Explainable AI predicting medication effectiveness, confidence scoring, and Case-Based Reasoning (Cosine Similarity of embeddings) to find similar patient outcomes.
- **Feedback Loop**: Doctors can mark outcomes as effective/ineffective.

## Instructions to Run in VS Code

### Prerequisites
- Python 3.9+
- Node.js
- MongoDB connection (local or Atlas)

### 1. Setup Backend
1. Open a terminal and navigate to the `backend` directory:
   ```bash
   
   ```cd backend
2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Setup Environment Variables:
   - Copy `.env.example` to `.env` or just use the created `.env` file and replace the `MONGO_URI` with your actual MongoDB connection string.
5. Train Models (Important before first run!):
   ```bash
   python ml/model_trainer.py
   ```
   *(This will generate synthetic data and save `.pkl` models)*
6. Start the Server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be running on `http://localhost:8000`. API docs available at `http://localhost:8000/docs`.

### 2. Setup Frontend
1. Open a new terminal and navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Vite server:
   ```bash
   npm run dev
   ```
4. Open the displayed local URL (usually `http://localhost:5173`) in your browser.

## Disclaimer
This system provides AI-assisted recommendations only. Do not use for actual medical prescription or treatment without professional review.
>>>>>>> 7973e7c (Initial commit for deployment)
