import hashlib
import hmac
import json
import os
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

import joblib
import structlog
from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI(
    title="Iris Prediction API",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = BASE_DIR / "model_artifacts"
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "audit.jsonl"

model = joblib.load(ARTIFACTS_DIR / "model.pkl")
metadata = joblib.load(ARTIFACTS_DIR / "model_metadata.pkl")


def get_model_metadata() -> dict:
    return {
        "model_version": metadata.get("model_version"),
        "mlflow_run_id": metadata.get("mlflow_run_id"),
        "git_sha": metadata.get("git_sha"),
    }


LOG_DIR.mkdir(parents=True, exist_ok=True)


def write_log(entry: dict) -> None:
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


structlog.configure(
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso", utc=True),
        structlog.processors.JSONRenderer(),
    ]
)

log = structlog.get_logger()


class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float
    user_id: str


HMAC_KEY = os.getenv("AUDIT_HMAC_KEY", "dev-secret-key")


def pseudonymize(user_id: str) -> str:
    return hmac.new(HMAC_KEY.encode(), user_id.encode(), hashlib.sha256).hexdigest()


def hash_input(payload: dict) -> str:
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


@app.middleware("http")
async def audit_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id
    start_time = time.perf_counter()
    response = await call_next(request)
    latency_ms = int((time.perf_counter() - start_time) * 1000)
    response.headers["X-Request-ID"] = request_id
    log.info(
        "http_request",
        request_id=request_id,
        method=request.method,
        endpoint=request.url.path,
        status_code=response.status_code,
        latency_ms=latency_ms,
    )
    return response


@app.get("/")
def root():
    return {"message": "Iris Prediction API is running"}


@app.get("/health")
def health():
    return {"status": "ok", **get_model_metadata()}


@app.post("/predict")
def predict(data: IrisInput, request: Request):
    start_time = time.perf_counter()
    features = [[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]]
    prediction = int(model.predict(features)[0])
    confidence = round(float(max(model.predict_proba(features)[0])), 4)
    latency_ms = int((time.perf_counter() - start_time) * 1000)
    request_id = request.state.request_id

    entry = {
        "request_id": request_id,
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        **get_model_metadata(),
        "input_hash": hash_input(data.model_dump(exclude={"user_id"})),
        "prediction": prediction,
        "confidence": confidence,
        "latency_ms": latency_ms,
        "user_id_pseudo": pseudonymize(data.user_id),
    }

    write_log(entry)
    log.info("prediction_generated", **entry)

    return {
        "request_id": request_id,
        "prediction": prediction,
        "confidence": confidence,
    }
