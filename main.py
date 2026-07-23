import os

from fastapi import FastAPI

app = FastAPI(
    title="Course Platform API",
    description="A simple production deployment demo",
    version="1.0.0",
)

# Harmless configuration values used to demonstrate environment variables.
APP_ENV = os.getenv("APP_ENV", "development")
WELCOME_MESSAGE = os.getenv(
    "WELCOME_MESSAGE",
    "Welcome to the local Course Platform API",
)


@app.get("/")
def root():
    return {
        "message": WELCOME_MESSAGE,
        "environment": APP_ENV,
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "environment": APP_ENV,
    }


@app.get("/courses")
def get_courses():
    return {
        "environment": APP_ENV,
        "courses": [
            {
                "id": 1,
                "title": "Python for Beginners",
                "duration": "4 weeks",
            },
            {
                "id": 2,
                "title": "React Development",
                "duration": "6 weeks",
            },
            {
                "id": 3,
                "title": "Production Backend Engineering",
                "duration": "8 weeks",
            },
        ],
    }