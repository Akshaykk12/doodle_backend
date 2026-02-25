from app.repository.memory_repo import StrokeRepository
class DrawingService:
    def __init__(self):
        self.repo = StrokeRepository()

    def add_stroke(self, stroke):
        self.repo.save(stroke)

    def get_strokes(self):
        return self.repo.get_all()