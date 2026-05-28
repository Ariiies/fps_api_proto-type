"""
FPS API — File Processing Service

FastAPI microservice that receives a PDF or image file, extracts its text content
using pdfplumber, and applies configurable regex patterns to return structured data
fields. Secured with API key authentication, rate limiting, and CORS middleware.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import logging
import uvicorn

# import modular configuration
from core import settings, configure_logging

# import routers
from routers import fps_router

# init logging first
configure_logging(debug=settings.DEBUG)
logger = logging.getLogger(__name__)
logger.info("FPS API starting — debug=%s", settings.DEBUG)

# initialize rate limiter
limiter = Limiter(key_func=get_remote_address)

# initialize FastAPI app
app = FastAPI()

# connect rate limiter to app
app.state.limiter = limiter

## register rate limit exception handler
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# configure CORS middleware (origins loaded from core.config)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["X-API-Key", "Content-Type", "Accept"],
)

# include routers - this connects the router endpoints to the app
# The file processor is available at /process-file/... (due to prefix in router)
app.include_router(fps_router)
                               

# run the app with uvicorn from command line with: python main.py, use reload=False and remove host for production/development without auto-reload
if __name__ == "__main__":
    uvicorn.run("main:app",
                host="0.0.0.0",
                port=8001, 
                reload=True,
               #ssl_keyfile="./key.pem",
               #ssl_certfile="./cert.pem" 
    )