from fastapi import APIRouter

from app.api.health import router as health_router
from app.api.routes_docs import router as docs_router
from app.api.routes_ai import router as ai_router
from app.api.routes_tools import router as tools_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(ai_router)
api_router.include_router(docs_router)
api_router.include_router(tools_router)
