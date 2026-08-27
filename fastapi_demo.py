from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "FastAPI is working!"
    }


@app.get("/student")
def get_student():
    return {
        "name": "Ramesh",
        "mark": 85,
        "grade": "B"
    }