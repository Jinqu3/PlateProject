from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent))

from fastapi import FastAPI
import uvicorn

from src.api.vehicle import router as vehicles_router
from src.api.drivers import router as drivers_router

app = FastAPI()
app.include_router(vehicles_router)
app.include_router(drivers_router)

if __name__ == '__main__':
    uvicorn.run("main:app", host="0.0.0.0", port=8000)