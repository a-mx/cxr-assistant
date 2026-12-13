import hmac
from contextlib import asynccontextmanager
from threading import Lock

from fastapi import FastAPI, File, Form, Header, HTTPException, UploadFile

from src.inference.config import API_TOKEN, MAX_UPLOAD_BYTES
from src.inference.schemas import GenerateResponse
from src.inference.service import InferenceService


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.service = InferenceService()
    app.state.lock = Lock()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/internal/v1/generate", response_model=GenerateResponse)
def generate(
    frontal: UploadFile = File(...),
    lateral: UploadFile | None = File(None),
    context: str = Form(""),
    x_inference_token: str = Header(""),
):
    if not API_TOKEN or not hmac.compare_digest(x_inference_token, API_TOKEN):
        raise HTTPException(status_code=401, detail="Unauthorized")

    frontal_data = frontal.file.read(MAX_UPLOAD_BYTES + 1)
    lateral_data = lateral.file.read(MAX_UPLOAD_BYTES + 1) if lateral else None

    if len(frontal_data) > MAX_UPLOAD_BYTES or (
        lateral_data is not None and len(lateral_data) > MAX_UPLOAD_BYTES
    ):
        raise HTTPException(status_code=413, detail="Image too large")

    with app.state.lock:
        result = app.state.service.generate(frontal_data, lateral_data, context)

    return GenerateResponse(
        report=result.report,
        bounding_boxes=result.bounding_boxes,
    )