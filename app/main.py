from fastapi import FastAPI

app = FastAPI(title="Baby DevOps")


@app.get("/")
def index():
    return {"message": "Hello from Baby DevOps!"}


@app.get("/health")
def health():
    # Used by Docker, load balancers and monitors to know the app is alive.
    return {"status": "ok"}
