# schemas/aa.py
from pydantic import BaseModel


class AAResponse(BaseModel):
    """a_a表响应"""
    id: int
    name: str
    
    class Config:
        from_attributes = True
