from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from ARGUS App with OpenProject ticket"}

@app.get("/health")
def health():
    return {"status": "healthy"}
