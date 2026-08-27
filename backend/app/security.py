from functools import lru_cache
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import httpx
from jose import jwt
from .config import get_settings

bearer = HTTPBearer(auto_error=False)


@lru_cache(maxsize=4)
def get_jwks(domain: str) -> dict:
    return httpx.get(f"https://{domain}/.well-known/jwks.json", timeout=5).raise_for_status().json()


def require_admin(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)) -> dict:
    settings = get_settings()
    if settings.environment == "development" and not settings.auth0_domain:
        return {"sub": "development-admin", "permissions": ["admin:all"]}
    if not credentials:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token")
    try:
        jwks = get_jwks(settings.auth0_domain)
        header = jwt.get_unverified_header(credentials.credentials)
        key = next(item for item in jwks["keys"] if item["kid"] == header["kid"])
        payload = jwt.decode(
            credentials.credentials,
            key=key,
            algorithms=["RS256"],
            audience=settings.auth0_audience,
            issuer=f"https://{settings.auth0_domain}/",
        )
    except Exception as exc:
        raise HTTPException(status_code=401, detail="Invalid access token") from exc
    permissions = payload.get("permissions", [])
    if "admin:all" not in permissions and "content:moderate" not in permissions:
        raise HTTPException(status_code=403, detail="Insufficient permission")
    return payload
