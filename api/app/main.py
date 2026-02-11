from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import text
from app.db.session import engine
from app.routes import auth

app = FastAPI(title="Bandmanager API", version="0.0.1")

app.include_router(auth.router)

@app.get("/ready")
def ready():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "ok", "db": "ok"}
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={"status": "not_ready", "db": "down", "error": str(e)},
        )

