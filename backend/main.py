from fastapi import  FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from routers import habit, users
from models import habitdb
from database import Base, engine
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind = engine)



app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def root():
    return {"message":"Backend is running"}

app.include_router(habit.router)
app.include_router(users.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host ="127.0.0.1", port = 8000, reload = True) #Uvicorn special lines to run with Python main.py

#Aprender:
#Que son los entornos como venv y por que se usa