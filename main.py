from fastapi import FastAPI
from routers.auth import router as auth_router
from routers.emotions import router as emotions_router
from routers.journals import router as journals_router
from routers.suggestions import router as suggestions_router

app = FastAPI(
    title="Emotion Detector API",
    docs_url="/docs",
    redoc_url="/redoc"
)


@app.get("/")
def home():
    return {"message": "Emotion Detector API is running"}


app.include_router(auth_router)
app.include_router(emotions_router)
app.include_router(journals_router)
app.include_router(suggestions_router)