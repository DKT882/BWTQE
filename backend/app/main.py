import logging

from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.infrastructure.database import check_db_connection


logger = logging.getLogger(__name__)


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    debug=settings.DEBUG
)


@app.get("/")
def root():

    return {
        "message": "Welcome to BWTQE API",
        "status": "running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


@app.get("/health/db")
def database_health():

    try:

        if check_db_connection():

            return {
                "status": "healthy",
                "database": "Neon PostgreSQL",
                "connection": "successful"
            }

    except SQLAlchemyError:

        logger.error("Database connection failed")

    raise HTTPException(
        status_code=503,
        detail="Database connection failed"
    )