from fastapi import FastAPI 
from app.api.routes import router as rest_router
from app.api.websockets import router as websocket_router

app = FastAPI(title="Doodle API")

app.include_router(rest_router)
app.include_router(websocket_router) 


@app.get("/")
def health_check():
    return {"status": "Doodle backend running 🚀"}