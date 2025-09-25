from app.auth import API_TOKEN
AUTH_HEADER = {'Authorization': f'Bearer {API_TOKEN}'}

import pytest

def test_create_missing_nombre(client):
    payload = {'correo': 'no-name@example.com'}
    r = client.post('/inscripciones', json=payload, headers=AUTH_HEADER)
    assert r.status_code == 422  # pydantic validation error

def test_create_email_invalid(client):
    payload = {'nombre': 'X', 'correo': 'not-an-email'}
    r = client.post('/inscripciones', json=payload, headers=AUTH_HEADER)
    assert r.status_code == 422
