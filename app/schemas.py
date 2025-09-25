from pydantic import BaseModel, EmailStr, constr
from typing import Optional
from datetime import datetime

class InscripcionBase(BaseModel):
    nombre: constr(min_length=2)
    correo: EmailStr
    telefono: Optional[constr(min_length=7, max_length=30)] = None
    nivel: Optional[str] = None
    observaciones: Optional[str] = None

class InscripcionCreate(InscripcionBase):
    pass

class Inscripcion(InscripcionBase):
    id: int
    creado_en: datetime

    class Config:
        orm_mode = True
