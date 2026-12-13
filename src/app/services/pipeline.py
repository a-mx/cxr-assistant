from pathlib import Path
import time
from dataclasses import dataclass, field
from flask import current_app
from src.app.models.analysis import Analysis
import requests
from io import BytesIO
from PIL import Image

@dataclass
class PipelineResult:
    report: str
    retrieved_cases: list[dict] = field(default_factory=list)
    bounding_boxes: list[dict] = field(default_factory=list)
    inference_time_ms: int = 0

def _image_upload(image_path: Path, filename: str) -> tuple[str, bytes, str]:
    with Image.open(image_path) as image:
        buffer = BytesIO()
        image.convert("RGB").save(buffer, format="PNG")

    return filename, buffer.getvalue(), "image/png"

def call_inference_api(
    image_path: Path,
    lateral_image_path: Path | None,
    context: str,
) -> dict:
    files = {
        "frontal": _image_upload(image_path, "frontal.png"),
    }

    if lateral_image_path is not None:
        files["lateral"] = _image_upload(lateral_image_path, "lateral.png")

    response = requests.post(
        f"{current_app.config['INFERENCE_URL'].rstrip('/')}/internal/v1/generate",
        files=files,
        data={"context": context},
        headers={
            "X-Inference-Token": current_app.config["INFERENCE_API_TOKEN"],
        },
        timeout=(10, 300),
    )
    response.raise_for_status()
    return response.json()

def analyze(
    image_path: Path,
    lateral_image_path: Path | None,
    question: str,
    top_k: int,
    patient_id: int,
    strategy: str = "image_only",
) -> PipelineResult:
    if strategy == "image_only":
        return image_only(
            image_path,
            lateral_image_path,
            question,
            top_k,
            patient_id,
        )

    if strategy == "retrieval":
        return retrieval(
            image_path,
            lateral_image_path,
            question,
            top_k,
            patient_id,
        )

    raise ValueError(f"Unknown strategy: {strategy}")

def image_only(
        image_path: Path,
        lateral_image_path: Path | None,
        question: str,
        top_k: int,
        patient_id: int,
    )-> PipelineResult: 
    start = time.perf_counter()
    
    registry = current_app.extensions["model_registry"]
    results = []

    context = "None" 

    generated = call_inference_api(
        image_path=image_path,
        lateral_image_path=lateral_image_path,
        context=context,
    )


    return PipelineResult(
        report=generated["report"],
        bounding_boxes=generated["bounding_boxes"],
        retrieved_cases=results,
        inference_time_ms=int((time.perf_counter() - start) * 1000),
    )


def retrieval(
    image_path: Path,
    lateral_image_path: Path | None,
    question: str,
    top_k: int,
    patient_id: int,
) -> PipelineResult:
    start = time.perf_counter()

    registry = current_app.extensions["model_registry"]

    histories = (
        Analysis.query
        .filter_by(patient_id=patient_id)
        .order_by(Analysis.created_at.desc())
        .limit(top_k)
        .all()
    )

    results = [
        {
            "analysis_id": analysis.id,
            "created_at": analysis.created_at.isoformat(),
            "report": analysis.current_report,
        }
        for analysis in histories
    ]

    if results:
        context = "\n\n".join(
            (
                f"Analysis date: {item['created_at']}\n"
                f"Report:\n{item['report']}"
            )
            for item in results
        )
    else:
        context = "No previous analyses for this patient."

    generated = call_inference_api(
        image_path=image_path,
        lateral_image_path=lateral_image_path,
        context=context,
    )


    return PipelineResult(
        report=generated["report"],
        bounding_boxes=generated["bounding_boxes"],
        retrieved_cases=results,
        inference_time_ms=int((time.perf_counter() - start) * 1000),
    )

