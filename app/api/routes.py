from fastapi import APIRouter
from app.domain.room import Room
from app.repository.memory_repo import StrokeRepository
from app.services.drawing_service import DrawingService
from app.domain.stroke import Stroke


router = APIRouter()
service = DrawingService()

@router.get("/strokes")
def get_strokes():
    return service.get_strokes()

@router.post("/strokes")
def add_stroke(stroke: Stroke):
    service.add_stroke(stroke)
    return {"message": "Stroke added successfully"}
