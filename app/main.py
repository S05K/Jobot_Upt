from fastapi import FastAPI
from app.api.v1.chatbot_routes import router as chatbot_router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse


app = FastAPI()

# Serve /static directory
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include chatbot route
app.include_router(chatbot_router)

# @app.get("/")
# def home():
#     return {"message": "FastAPI Server Running Successfully 🚀"}

@app.get("/", include_in_schema=False)
async def serve_homepage():
    return FileResponse("static/index.html", media_type="text/html")
