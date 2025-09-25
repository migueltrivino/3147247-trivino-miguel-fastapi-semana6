def test_missing_token(client):
    r = client.get('/inscripciones')
    assert r.status_code == 401

def test_invalid_token(client):
    r = client.get('/inscripciones', headers={'Authorization': 'Bearer wrong'})
    assert r.status_code == 403
