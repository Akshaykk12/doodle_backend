from app.domain.room import Room

class StrokeRepository:
    def __init__(self):
        self.room = Room()

    def save(self, stroke):
        self.room.add_stroke(stroke)

    def get_all(self):
        return self.room.strokes