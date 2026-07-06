
# routes/__init__.py
from routes.user import router as user_router
from routes.aa import router as aa_router

__all__ = ['user_router', 'aa_router']
