
# Predictive Maintenance Model (Production-ready sample)

**Stack:** Python, Scikit-learn, FastAPI, MLflow (local), Docker

This project includes:
- Synthetic dataset generation (`train_model.py`)
- Training a RandomForest classifier and saving a joblib model
- FastAPI service exposing `/predict` endpoint that loads the trained model
- Docker Compose to run a model server

## Quickstart (local)
1. Create a virtualenv and install requirements: `pip install -r requirements.txt`
2. Train model: `python train_model.py --output model.joblib`
3. Run API: `uvicorn app.main:app --reload --port 8100`
4. Request prediction:
   ```bash
   curl -X POST http://localhost:8100/predict -H 'Content-Type: application/json' -d '{"temperature": 45.1, "vibration": 0.12}'
   ```
