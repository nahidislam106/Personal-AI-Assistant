from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import logging
from contextlib import asynccontextmanager

from .config import settings
from .database import init_db, get_db
from .api import data_router, chat_router
from . import crud

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Rate limiter
limiter = Limiter(key_func=get_remote_address)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    logger.info("Starting Personal AI Assistant API...")
    
    # Initialize database
    init_db()
    logger.info("✓ Database initialized")
    
    # Initialize embeddings with existing data
    try:
        db = next(get_db())
        documents = crud.get_all_data_for_embeddings(db)
        
        if documents:
            from .services.retrieval import retrieval_service
            retrieval_service.update_index(documents)
            logger.info(f"✓ Loaded {len(documents)} documents into embeddings index")
        else:
            logger.info("⚠ No documents found. Add some data to enable AI features!")
    except Exception as e:
        logger.error(f"✗ Error initializing embeddings: {e}")
    
    logger.info("🚀 API is ready!")
    
    yield
    
    # Shutdown
    logger.info("Shutting down...")


# Create FastAPI app
app = FastAPI(
    title="Personal AI Assistant API",
    description="API for a conversational AI assistant that answers questions using personal data",
    version="1.0.0",
    lifespan=lifespan
)

# Add rate limiter
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all requests"""
    logger.info(f"{request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"Status: {response.status_code}")
    return response


# Root endpoint
@app.get("/")
@limiter.limit(f"{settings.rate_limit_per_minute}/minute")
async def root(request: Request):
    """Root endpoint with API info"""
    return {
        "name": "Personal AI Assistant API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "endpoints": {
            "chat": "/api/chat",
            "profile": "/api/profile",
            "education": "/api/education",
            "projects": "/api/projects",
            "skills": "/api/skills",
            "notes": "/api/notes"
        }
    }


# Health check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


# Include routers
app.include_router(
    data_router,
    prefix="/api",
    tags=["Personal Data"]
)

app.include_router(
    chat_router,
    prefix="/api",
    tags=["AI Chat"]
)


# Error handlers
@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    """Handle 404 errors"""
    return JSONResponse(
        status_code=404,
        content={"detail": "Resource not found"}
    )


@app.exception_handler(500)
async def internal_error_handler(request: Request, exc):
    """Handle 500 errors"""
    logger.error(f"Internal error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
