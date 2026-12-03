from fastapi import FastAPI
from datetime import datetime
import socket

app = FastAPI(title="Sample FastAPI App")


@app.get("/")
def root():
    return {"message": "Welcome to the Sample FastAPI App"}


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/details")
def details():
    return {"name": "Sample FastAPI App", 
    "version": "1.0.1", 
    "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "hostname": socket.gethostname()}

@app.get("/version")
def version():
    return {"version": "1.0.14"}
