from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Smart Recruitment System API Running"}
