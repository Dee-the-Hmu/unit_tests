from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
def home():
    return {"status": "ok"}

@app.get("/health")
def health():
    return {"message": "healthy"}

@app.post("/users", status_code=201)
def create_user(name: str):
    return {"name": name}



