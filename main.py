from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from ARGUS App with OpenProject"}

@app.get("/health")
def health():
    return {"status": "healthy"}
