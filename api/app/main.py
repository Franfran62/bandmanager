from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os
import psycopg

app = FastAPI(title="Bandmanager API")


def build_db_dsn() -> str:
    """
    Construit la "DSN" Postgres (une chaîne de connexion).
    On récupère les infos depuis les variables d'environnement.
    """
    host = os.getenv("DB_HOST", "")
    port = os.getenv("DB_PORT", "")
    db = os.getenv("DB_NAME", "")
    user = os.getenv("DB_USER", "")
    password = os.getenv("DB_PASSWORD", "")

    return f"host={host} port={port} dbname={db} user={user} password={password}"


def ping_db(timeout_seconds: int = 2) -> None:
    """
    Vérifie que Postgres répond.
    - Si tout va bien : ne renvoie rien (pas d'erreur).
    - Si problème : lève une exception (on la gère plus haut).
    """
    dsn = build_db_dsn()
    with psycopg.connect(dsn, connect_timeout=timeout_seconds) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
            cur.fetchone()


@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}


@app.get("/health")
def health():
    """
    Liveness: on teste l'API.
    - Si API OK -> 200
    """
    return {"status": "ok"}



@app.get("/ready")
def ready():
    """
    Readiness: on teste la liaison API + DB.
    - Si liaison DB OK -> 200
    - Si liaison DB KO -> 503
    """
    try:
        ping_db(timeout_seconds=2)
        return {"status": "ok", "db": "ok"}
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={"status": "not_ready", "db": "down", "error": str(e)},
        )
