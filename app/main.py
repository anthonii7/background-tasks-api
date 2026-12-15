from fastapi import FastAPI

from app.routers import reports

app = FastAPI(title="Background Tasks Demo", description="Reports and notifications that finish after the response")

app.include_router(reports.router, prefix="/reports", tags=["reports"])


@app.get("/")
def root():
    return {"app": "Background Tasks Demo", "docs": "/docs"}
