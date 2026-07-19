from fastapi import FastAPI

app = FastAPI(title="Sample FastAPI App")


@app.get("/")
def root():
    return {"message": "Welcome to the Sample FastAPI App"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {"version": "1.0.0"}
