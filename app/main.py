from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, db, auth

# crear tablas
models.Base.metadata.create_all(bind=db.engine)

app = FastAPI(title='Academia Baile - Inscripciones (Miguel Triviño)')

# dependencia para obtener sesión
def get_db():
    db_s = db.SessionLocal()
    try:
        yield db_s
    finally:
        db_s.close()

@app.post('/inscripciones', response_model=schemas.Inscripcion, status_code=201)
def create_inscripcion(payload: schemas.InscripcionCreate, token: str = Depends(auth.get_token), session: Session = Depends(get_db)):
    ins = models.DanceInscripcion(
        nombre=payload.nombre,
        correo=payload.correo,
        telefono=payload.telefono,
        nivel=payload.nivel,
        observaciones=payload.observaciones
    )
    session.add(ins)
    session.commit()
    session.refresh(ins)
    return ins

@app.get('/inscripciones/{ins_id}', response_model=schemas.Inscripcion)
def get_inscripcion(ins_id: int, token: str = Depends(auth.get_token), session: Session = Depends(get_db)):
    ins = session.query(models.DanceInscripcion).filter(models.DanceInscripcion.id == ins_id).first()
    if not ins:
        raise HTTPException(status_code=404, detail='Inscripción no encontrada')
    return ins

@app.get('/inscripciones', response_model=list[schemas.Inscripcion])
def list_inscripciones(token: str = Depends(auth.get_token), session: Session = Depends(get_db)):
    items = session.query(models.DanceInscripcion).order_by(models.DanceInscripcion.id.desc()).all()
    return items

@app.put('/inscripciones/{ins_id}', response_model=schemas.Inscripcion)
def update_inscripcion(ins_id: int, payload: schemas.InscripcionCreate, token: str = Depends(auth.get_token), session: Session = Depends(get_db)):
    ins = session.query(models.DanceInscripcion).filter(models.DanceInscripcion.id == ins_id).first()
    if not ins:
        raise HTTPException(status_code=404, detail='Inscripción no encontrada')
    for k, v in payload.dict().items():
        setattr(ins, k, v)
    session.commit()
    session.refresh(ins)
    return ins

@app.delete('/inscripciones/{ins_id}', status_code=204)
def delete_inscripcion(ins_id: int, token: str = Depends(auth.get_token), session: Session = Depends(get_db)):
    ins = session.query(models.DanceInscripcion).filter(models.DanceInscripcion.id == ins_id).first()
    if not ins:
        raise HTTPException(status_code=404, detail='Inscripción no encontrada')
    session.delete(ins)
    session.commit()
    return None
