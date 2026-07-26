from fastapi import FastAPI

app = FastAPI(
    title="AI-English-Learning API",
    version="0.1.0"
)


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "project": "AI-English-Learning",
        "version": "0.1.0"
    }