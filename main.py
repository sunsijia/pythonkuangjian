from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings
from database import engine, Base
from routes import user_router, aa_router
from utils.logger import setup_logger
import uvicorn
import logging

logger = setup_logger()

Base.metadata.create_all(bind=engine)
logger.info("数据库表创建成功")

app = FastAPI(
    title=settings.app_config.get('name', 'API Framework'),
    version=settings.app_config.get('version', '1.0.0'),
    debug=settings.app_config.get('debug', False)
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router, prefix="/api/v1")
app.include_router(aa_router, prefix="/api/v1")

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "Welcome to Python API Framework",
        "version": settings.app_config.get('version', '1.0.0'),
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


if __name__ == "__main__":
    app_config = settings.app_config
    logger.info(f"启动服务器: {app_config.get('host')}:{app_config.get('port')}")
    uvicorn.run(
        "main:app",
        host=app_config.get('host', '0.0.0.0'),
        port=app_config.get('port', 8000),
        reload=app_config.get('debug', False)
    )
