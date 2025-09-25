from fastapi import Header, HTTPException, status, Depends

# Para simplicidad: token fijo para el ejercicio.
API_TOKEN = "secret-trivigno-token-3147247"

def get_token(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing Authorization header")
    # Esperamos "Bearer <token>"
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != 'bearer' or parts[1] != API_TOKEN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid token")
    return parts[1]
