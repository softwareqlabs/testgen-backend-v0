from fastapi import HTTPException, status, Header
from typing import Optional
from app.core.config import settings

async def verify_api_key(x_api_key: Optional[str] = Header(None)):
    """
    Verify API key from X-API-Key header.
    If no API key is configured, all requests are allowed.
    """
    api_keys = settings.get_api_keys()

    if not api_keys:
        # No API keys configured, allow all requests
        return True
    
    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing X-API-Key header"
        )
    
    if x_api_key not in api_keys:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key"
        )
    
    return True