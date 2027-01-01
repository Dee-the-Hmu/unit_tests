from fastapi import FastAPI, Header, HTTPException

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

# Header(...) tells FastAPI to get authorization from an HTTP request header 
# Header(default=None) = the header is optional, use None if missing
@app.get("/private")
def private_route(authorization: str | None = Header(default=None)): 
    if authorization != "Bearer YOUR_TOKEN":
        raise HTTPException(status_code=401)

    return {"message": "Welcome"}

