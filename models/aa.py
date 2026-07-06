# models/aa.py
from sqlalchemy import Column, Integer, String
from database.base import Base


class AA(Base):
    """a_a表模型 - fenzhan数据库"""
    __tablename__ = "a_a"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    
    def __repr__(self):
        return f"<AA(id={self.id}, name='{self.name}')>"
