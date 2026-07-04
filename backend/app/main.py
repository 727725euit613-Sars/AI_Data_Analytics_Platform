from fastapi import FastAPI

app = FastAPI(
    title="AI Data Analytics Platform API",
    version="1.0.0",
    description="Backend API for AI Data Analytics Platform"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to AI Data Analytics Platform API 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }