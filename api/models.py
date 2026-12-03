from sqlalchemy import Column, Integer, String, Boolean, DateTime,engine
from sqlalchemy.ext.declarative import declarative_base
from .database import Base  


class TareaDB(Base):
    __tablename__ = 'tareas'

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    contenido = Column(String, nullable=False)
    fecha_vencimiento = Column(DateTime, nullable=False)
    completada = Column(Boolean, default=False, nullable=False)



   