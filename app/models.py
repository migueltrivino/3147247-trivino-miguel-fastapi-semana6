from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from .db import Base

class DanceInscripcion(Base):
    __tablename__ = 'dance_inscripciones'  # prefijo dance_
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(120), nullable=False)
    correo = Column(String(150), nullable=False, index=True)
    telefono = Column(String(40), nullable=True)
    nivel = Column(String(60), nullable=True)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())
    observaciones = Column(Text, nullable=True)
