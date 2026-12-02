from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message":"welcome to fastapi"}

# Lesson - 1
@app.get("/health")
def hello():
    return {"health": "Ok"}
# @app.get("/health")
# def hello():
#     return {"health": "Ok"}

@app.get("/greet/{name}")
def greet(name:str):
    return {"name":name}
# @app.get("/greet/{name}")
# def greet(name: str):
#     return {"message": f"Hello, {name}!"}

@app.get("/square/{number}")
def sqr(number:int):
    return {"Square":number**2}
# @app.get("/square/{number}")
# def calculate_square(number: int):
#     return {
#         "number": number,
#         "square": number ** 2
#     }

from fastapi import FastAPI
from pydantic import BaseModel

class userschema(BaseModel):
    name: str
    age: int
    email: str

@app.post("/users", status_code=201)
def userdetail(user: userschema):
    return {
    "message": "User created successfully",
    "user": user.model_dump()
}