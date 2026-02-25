class Room:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Room, cls).__new__(cls)
            cls._instance.strokes = []
            cls._instance.clients = set()
        return cls._instance

    def add_stroke(self, stroke):
        self.strokes.append(stroke)

    def get_strokes(self):
        return self.strokes