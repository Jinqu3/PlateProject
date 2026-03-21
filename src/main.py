from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent))

from fastapi import FastAPI
import uvicorn

from src.api.vehicle import router as vehicle_router

app = FastAPI()
app.include_router(vehicle_router)

if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000)