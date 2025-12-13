from app.router.router import router as generate_shorts
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware





app = FastAPI(
    title="FastAPI Clip Generator",
    version="1.0.0",
    lifespan=None)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate_shorts)

@app.get("/", tags=["health"])
def health():
    return {
        "message": "FastAPI Clip Generator",
        "version": "1.0.0",
        "status": "ok"
    }



