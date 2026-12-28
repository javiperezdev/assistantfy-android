from fastapi import FastAPI

from app.routers import business

app = FastAPI(title="Assistantfy API")
app.include_router(business.router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
