from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Boolean
from database import Base

class Comanda(Base):
    __tablename__ = "comandas"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    numero_mesa: Mapped[int] = mapped_column(nullable=False)
    pedidos: Mapped[str] = mapped_column(String(100), nullable=False)
    adicional: Mapped[str] = mapped_column(String(200), nullable=True)
    situacao: Mapped[bool] = mapped_column(default=False, nullable=False)