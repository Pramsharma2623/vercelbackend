from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from metrics import calculate_metrics

app = FastAPI()

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/metrics")
def get_metrics():
    return calculate_metrics()