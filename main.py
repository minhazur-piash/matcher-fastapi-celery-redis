import uvicorn
from fastapi import FastAPI

from matching_router import matching_router

app = FastAPI()

app.include_router(matching_router, prefix="/matches")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",  # nosec B104
        port=8000,
        reload=True,
    )
