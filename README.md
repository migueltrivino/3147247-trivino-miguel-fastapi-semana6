# Academia Baile - Inscripciones (TRIVIÑO LOPEZ)

Entrega para la ficha 3147247. Proyecto de ejemplo con API en FastAPI para gestionar inscripciones.

## Cómo ejecutar
1. Crear y activar virtualenv.
2. Instalar dependencias: `pip install -r requirements.txt`
3. Iniciar servidor: `uvicorn app.main:app --reload`
4. Token de autorización (Bearer): secret-trivigno-token-3147247
5. Ejecutar tests: `pytest`

## Estructura
- `app/` - código principal
- `sql/dance_schema.sql` - script para crear la tabla
- `tests/` - pruebas automatizadas (pytest)
