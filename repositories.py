from sqlalchemy.orm import Session
from models import Comanda


def create_tab(db:Session, tab_dict):
    tab = Comanda(**tab_dict)
    db.add(tab)
    db.commit()
    db.refresh(tab)
    return tab

def get_all_tabs(db: Session):
    return db.query(Comanda).all()

def get_tab_by_id(db: Session, tab_id: int):
    return db.query(Comanda).filter(Comanda.id == tab_id).first()

def update_tab(db: Session,tab_data: dict,tab_id: int):
    tab = db.query(Comanda).filter(Comanda.id == tab_id).first()
    
    if not tab:
        return None

    for key, value in tab_data.items():
        setattr(tab, key, value)
    
    db.commit()
    db.refresh(tab)
    return tab

def delete_comanda(db: Session, comanda_id: int):
    comanda = db.query(Comanda).filter(Comanda.id == comanda_id).first()
    
    if not comanda:
        return None

    db.delete(comanda)
    db.commit()
    return comanda