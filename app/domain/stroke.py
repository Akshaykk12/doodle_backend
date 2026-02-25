from pydantic import BaseModel
from typing import List, Tuple

class Stroke(BaseModel):
    points: List[Tuple[float, float]]
    color: str
    thickness: float    