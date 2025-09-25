-- Archivo: dance_schema.sql
-- Base de pruebas: test_dance.sqlite
CREATE TABLE IF NOT EXISTS dance_inscripciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    correo TEXT NOT NULL,
    telefono TEXT,
    nivel TEXT,
    observaciones TEXT,
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP
);
