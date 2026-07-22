import time
from collections import defaultdict
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import settings
from app.api.routes import router as api_router

# Initialize FastAPI App
app = FastAPI(
    title="Fetchly Backend API",
    description="Video Downloader API supporting TikTok, Instagram, and YouTube",
    version="1.0.0",
    debug=settings.DEBUG
)

# CORS Configuration
origins = settings.CORS_ORIGINS
if isinstance(origins, str):
    import json
    try:
        origins = json.loads(origins)
    except Exception:
        origins = [origins]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory store for rate limiting: {client_ip: [request_timestamps]}
ip_request_history = defaultdict(list)

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    """
    In-memory rate limiting middleware.
    Limits requests from each IP based on RATE_LIMIT_PER_MINUTE setting.
    """
    # Skip rate limiting for root welcome endpoint
    if request.url.path == "/":
        return await call_next(request)

    client_ip = request.client.host if request.client else "unknown"
    current_time = time.time()
    window = 60  # 60 seconds

    # Prune old timestamps
    ip_request_history[client_ip] = [
        t for t in ip_request_history[client_ip] if current_time - t < window
    ]

    # Verify limit
    if len(ip_request_history[client_ip]) >= settings.RATE_LIMIT_PER_MINUTE:
        return JSONResponse(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            content={
                "success": False,
                "error": "Too Many Requests",
                "detail": "Rate limit exceeded. Please try again later."
            }
        )

    # Record current timestamp
    ip_request_history[client_ip].append(current_time)

    # Dictionary cleanup to avoid memory leak
    if len(ip_request_history) > 10000:
        expired_ips = [
            ip for ip, times in ip_request_history.items()
            if not times or current_time - times[-1] > window
        ]
        for ip in expired_ips:
            del ip_request_history[ip]

    return await call_next(request)

@app.middleware("http")
async def security_headers_middleware(request: Request, call_next):
    """
    Enforces web security headers (nosniff, frame protection, XSS protection).
    """
    response = await call_next(request)
    if settings.ENFORCE_SECURITY_HEADERS:
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

# Register API router
app.include_router(api_router, prefix="/api")

@app.get("/")
async def root():
    """
    Root endpoint redirect/welcome message.
    """
    return {
        "message": "Welcome to Fetchly Video Downloader API!",
        "documentation": "/docs",
        "health_check": "/api/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
