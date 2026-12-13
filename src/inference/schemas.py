from typing import Literal
from pydantic import BaseModel, Field


class BoundingBox(BaseModel):
    label: str
    view: Literal["frontal", "lateral"]
    x0: float = Field(ge=0, le=1)
    y0: float = Field(ge=0, le=1)
    x1: float = Field(ge=0, le=1)
    y1: float = Field(ge=0, le=1)


class GenerateResponse(BaseModel):
    report: str
    bounding_boxes: list[BoundingBox]