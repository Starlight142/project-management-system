from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter()


def build_health_payload() -> dict[str, str]:
    settings = get_settings()
    return {
        "status": "ok",
        "service": "backend",
        "environment": settings.ENVIRONMENT,
        "database_driver": "postgresql",
    }


@router.get("/health", summary="API v1 health check")
def health_check() -> dict[str, str]:
    return build_health_payload()
