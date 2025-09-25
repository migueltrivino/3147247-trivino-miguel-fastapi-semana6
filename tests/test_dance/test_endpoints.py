from app.auth import API_TOKEN

AUTH_HEADER = {'Authorization': f'Bearer {API_TOKEN}'}

def test_create_inscripcion_success(client):
    payload = {
        'nombre': 'TRIVIÑO LOPEZ',
        'correo': 'trivigno@example.com',
        'telefono': '3015551234',
        'nivel': 'Intermedio',
        'observaciones': 'Interesado en salsa y bachata'
    }
    r = client.post('/inscripciones', json=payload, headers=AUTH_HEADER)
    assert r.status_code == 201
    data = r.json()
    assert data['nombre'] == payload['nombre']
    assert 'id' in data

def test_get_inscripcion(client):
    # crear primero
    payload = {'nombre': 'Prueba', 'correo': 'p@example.com'}
    r = client.post('/inscripciones', json=payload, headers=AUTH_HEADER)
    assert r.status_code == 201
    ins_id = r.json()['id']

    r2 = client.get(f'/inscripciones/{ins_id}', headers=AUTH_HEADER)
    assert r2.status_code == 200
    assert r2.json()['id'] == ins_id

def test_list_inscripciones(client):
    r = client.get('/inscripciones', headers=AUTH_HEADER)
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_update_inscripcion(client):
    payload = {'nombre': 'Actualizar', 'correo': 'a@example.com'}
    r = client.post('/inscripciones', json=payload, headers=AUTH_HEADER)
    ins_id = r.json()['id']

    update = {'nombre': 'Actualizado', 'correo': 'a2@example.com'}
    r2 = client.put(f'/inscripciones/{ins_id}', json=update, headers=AUTH_HEADER)
    assert r2.status_code == 200
    assert r2.json()['nombre'] == 'Actualizado'

def test_delete_inscripcion(client):
    payload = {'nombre': 'Eliminar', 'correo': 'e@example.com'}
    r = client.post('/inscripciones', json=payload, headers=AUTH_HEADER)
    ins_id = r.json()['id']

    r2 = client.delete(f'/inscripciones/{ins_id}', headers=AUTH_HEADER)
    assert r2.status_code == 204

    r3 = client.get(f'/inscripciones/{ins_id}', headers=AUTH_HEADER)
    assert r3.status_code == 404
