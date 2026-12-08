import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
        allow_origins=["*"]
)
@app.get("/")
def read_root():
    return {"Hello World from simple python app"}

@app.get("/health")
def read_health():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run("lint:app", host="0.0.0.0", reload=True, port=8000)
