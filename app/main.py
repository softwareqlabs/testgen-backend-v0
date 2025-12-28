from fastapi import FastAPI, Depends
from fastapi.responses import Response
from app.core.logging_config import setup_logging
from app.core.auth import verify_api_key
from app.core.rate_limiting import setup_rate_limiting
from app.api.testgen import router as testgen_router
from app.api.health import router as health_router, get_health_status
from app.api.upload import router as upload_router
from app.api.profile import router as profile_router

setup_logging()

app = FastAPI(title="TestGen Backend")
setup_rate_limiting(app)

# Public routes (no auth/rate limit)
app.include_router(health_router, prefix="/api")

# Protected routes (require API key + rate limited)
app.include_router(
    testgen_router, 
    prefix="/api",
    dependencies=[Depends(verify_api_key)]
)
app.include_router(
    upload_router, 
    prefix="/api",
    dependencies=[Depends(verify_api_key)]
)
app.include_router(
    profile_router, 
    prefix="/api",
    dependencies=[Depends(verify_api_key)]
)

@app.get("/")
async def root():
    return await get_health_status()

@app.get("/favicon.ico")
async def favicon():
    return Response(status_code=204)