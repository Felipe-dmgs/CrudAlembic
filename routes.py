from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import repositories as repo

router = APIRouter()

@router.post("/tabs")
def create_comanda(comanda: dict, db: Session = Depends(get_db)):
    return repo.create_tab(db,comanda)

@router.get("/tabs")
def get_all_comandas(db: Session = Depends(get_db)):
    return repo.get_all_tabs(db)

@router.get("/tabs/{tab_id}")
def get_comanda(comanda_id: int, db: Session = Depends(get_db)):
    comanda = repo.get_tab_by_id(db,comanda_id)
    if not comanda:
        raise HTTPException(status_code=404, detail="Comanda não Encontrada")
    
    return comanda

@router.put("/{comanda_id}")
def update_comanda(comanda_id: int, comanda: dict, db: Session = Depends(get_db)):
    updated = repo.update_comanda(db, comanda_id, comanda)
    
    if not updated:
        raise HTTPException(status_code=404, detail="Comanda não encontrada")
    
    return updated

@router.delete("/{comanda_id}")
def delete_comanda(comanda_id: int, db: Session = Depends(get_db)):
    deleted = repo.delete_comanda(db, comanda_id)
    
    if not deleted:
        raise HTTPException(status_code=404, detail="Comanda não encontrada")
    
    return {"message": "Comanda deletada com sucesso"}