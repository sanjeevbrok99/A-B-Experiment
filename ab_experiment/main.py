from fastapi import FastAPI

app = FastAPI(title="A/B Experimentation Service")


@app.get("/health")
def health_check():
    return {"status": "ok"}
