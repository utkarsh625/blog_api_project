from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY = "mysecret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")


# Token Create
def create_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# Token Verify
def verify_token(token: str = Depends(oauth2_schema)):
    try:

        # ERROR:
        # You used jwt.encode() here.
        # encode() is used for creating token, not verifying token.

        # WRONG:
        # payload = jwt.encode(token, SECRET_KEY, algorithms=ALGORITHM)

        # CORRECT:
        # jwt.decode() is used for verifying token.
        # Also algorithms must be in list format.

        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        return payload

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid Token")