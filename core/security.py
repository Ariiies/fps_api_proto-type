from fastapi import Depends, HTTPException, status, Request
from fastapi.security.api_key import APIKeyHeader
import logging
import secrets
from .config import settings

logger = logging.getLogger(__name__)

# define the API key header dependency
api_key_header = APIKeyHeader(name=settings.API_KEY_NAME, auto_error=False)

async def validate_api_key(
    request: Request, 
    api_key: str = Depends(api_key_header)):
    #validate that the API Key is present in the headers and is correct.
    if api_key is None:
        logger.warning("[401] Missing API key — IP: %s  %s %s", request.client.host, request.method, request.url.path)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Missing API key."
        )

    expected = (settings.API_KEY_VALUE or "").strip()
    provided = api_key.strip()

    # securely compare the provided API key with the expected value
    if secrets.compare_digest(provided, expected):
        return provided

    logger.warning("[403] Invalid API key — IP: %s  %s %s", request.client.host, request.method, request.url.path)
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Access denied: Credentials are invalid.",
    )