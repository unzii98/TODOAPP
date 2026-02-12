from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

# Enable detailed logging
logging.basicConfig(level=logging.DEBUG)

from auth import auth_router
from todos import todos_router

app = FastAPI(
    title="Todo API",
    version="1.0.0"
)

# ✅ CORS CONFIG (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# include routers
app.include_router(auth_router)
app.include_router(todos_router)

# Add exception handler for debugging
from fastapi.responses import JSONResponse

@app.exception_handler(Exception)
async def custom_exception_handler(request, exc):
    import traceback
    print(f"Unhandled exception: {exc}")
    print(f"Traceback: {traceback.format_exc()}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error", "error": str(exc)}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)