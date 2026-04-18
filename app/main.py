from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="AI Debugging Assistant")
app.include_router(router)

@app.get("/")
def root():
    return {"message": "AI Debugger API is running"}