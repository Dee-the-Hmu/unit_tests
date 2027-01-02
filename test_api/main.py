from fastapi import FastAPI, Header, HTTPException, Response, Cookie
from pydantic import BaseModel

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

# Response = HTTP response sent back to the client
@app.post("/login")
def login(response: Response): 
    response.set_cookie(key="session_id", value="abc123")
    
    return {"message": "Logged in"}

@app.get("/profile")
def profile(session_id: str | None = Cookie(default=None)):
    if session_id != "abc123":
        return {"error": "Unauthorized"}

    return {"user": "Dee"}


users = {
    1: {"id": 1, "name": "Dee"}
}
@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = users.get(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user

id = 2
class UserInput(BaseModel):
    name: str

@app.post("/users-manually")
def create_user1(user: UserInput):
    global id

    users[id] = {"id": id, "name": user.name}
    id += 1

    return users[id - 1]


