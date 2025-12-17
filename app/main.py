from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from app.api.routes import router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(
    title="InnovPharma Agentic AI",
    description="Agentic AI backend for drug repurposing intelligence",
    version="1.0"
)

app.include_router(router)

@app.get("/")
def health_check():
    return {"status": "Backend running"}
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # OK for hackathon / demo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)