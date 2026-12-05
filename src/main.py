
from fastapi import FastAPI

# Import routers
from src.tenants.routes import router as tenant_router
from src.auth.routes import router as auth_router
from src.tenants.record_routes import router as record_router
from src.integrations.routes import router as integration_router


# Initialize FastAPI application FIRST
app = FastAPI(
    title="Enterprise AI Platform",
    version="1.0.0"
)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Enterprise AI Platform is running"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Register API routers
app.include_router(tenant_router)
app.include_router(auth_router)
app.include_router(record_router)
app.include_router(integration_router)
