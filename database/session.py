# database/session.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config.settings import settings
import os


db_config = settings.database_config
db_type = db_config.get('type', 'sqlite')

if db_type == 'mysql':
    mysql_conf = db_config.get('mysql', {})
    DATABASE_URL = (
        f"mysql+pymysql://{mysql_conf['user']}:{mysql_conf['password']}"
        f"@{mysql_conf['host']}:{mysql_conf['port']}/{mysql_conf['database']}"
        f"?charset=utf8mb4"
    )
else:
    db_path = db_config.get('path', 'data/app.db')
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    DATABASE_URL = f"sqlite:///{db_path}"

engine = create_engine(
    DATABASE_URL,
    pool_size=db_config.get('pool_size', 10),
    echo=db_config.get('echo', False)
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 第二个数据库连接 - fenzhan
fenzhan_conf = db_config.get('mysql_fenzhan', {})
FENZHAN_DATABASE_URL = (
    f"mysql+pymysql://{fenzhan_conf['user']}:{fenzhan_conf['password']}"
    f"@{fenzhan_conf['host']}:{fenzhan_conf['port']}/{fenzhan_conf['database']}"
    f"?charset=utf8mb4"
)

fenzhan_engine = create_engine(
    FENZHAN_DATABASE_URL,
    pool_size=db_config.get('pool_size', 10),
    echo=db_config.get('echo', False)
)

FenzhanSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=fenzhan_engine)


def get_db():
    """获取数据库会话 - test 数据库"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_fenzhan_db():
    """获取数据库会话 - fenzhan 数据库"""
    db = FenzhanSessionLocal()
    try:
        yield db
    finally:
        db.close()
