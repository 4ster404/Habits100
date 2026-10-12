from fastapi import  FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from routers import habit

app = FastAPI()

@app.get("/")
def root():
    return {"message":"Backend is running"}

app.include_router(habit.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host ="127.0.0.1", port = 8000, reload = True) #Uvicorn special lines to run with Python main.py

