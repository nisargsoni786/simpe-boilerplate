"""
Register all web module routers and expose them for the app.

Import routers from each module and include them here.
Application includes these via: include_router(health_router), include_router(api_router, prefix=...).
"""

from fastapi import APIRouter

from app.web.health.controller import health_router
from app.web.user_management.controller import user_management_router

# Health at root; rest under api_router (mounted with API_V1_PREFIX in application) 
api_router = APIRouter()
api_router.include_router(user_management_router)
# api_router.include_router(other_router, prefix="/other", tags=["Other"])

__all__ = ["health_router", "api_router"]
