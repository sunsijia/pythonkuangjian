# routes/aa.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_fenzhan_db
from models.aa import AA
from schemas.aa import AAResponse

router = APIRouter(prefix="/aa", tags=["Fenzhan数据库-a_a表"])


@router.get("/", response_model=List[AAResponse], summary="查询a_a表所有数据")
def get_aa_list(skip: int = 0, limit: int = 100, db: Session = Depends(get_fenzhan_db)):
    """查询 fenzhan 数据库中 a_a 表的所有记录"""
    aa_list = db.query(AA).offset(skip).limit(limit).all()
    return aa_list


@router.get("/{aa_id}", response_model=AAResponse, summary="根据ID查询a_a表")
def get_aa(aa_id: int, db: Session = Depends(get_fenzhan_db)):
    """根据ID查询 a_a 表的单条记录"""
    aa = db.query(AA).filter(AA.id == aa_id).first()
    if not aa:
        raise HTTPException(status_code=404, detail="记录不存在")
    return aa


@router.get("/search/{name}", response_model=List[AAResponse], summary="根据名称搜索")
def search_aa_by_name(name: str, db: Session = Depends(get_fenzhan_db)):
    """根据名称模糊查询 a_a 表"""
    aa_list = db.query(AA).filter(AA.name.like(f"%{name}%")).all()
    return aa_list
