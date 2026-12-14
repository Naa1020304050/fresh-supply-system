import hashlib
import secrets
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from sqlalchemy.exc import IntegrityError
from core.database import get_db
from core.config import ADMIN_KEY
from models.user import User

basic = HTTPBasic()


def digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 600000).hex()


def register(db, data, key):
    role = "viewer"
    if key is not None:
        if not ADMIN_KEY or not secrets.compare_digest(key.encode(), ADMIN_KEY.encode()):
            raise HTTPException(403, "Invalid admin key")
        role = "admin"
    salt = secrets.token_hex(16)
    secret = salt + ":" + digest(data.password.get_secret_value(), salt)
    db.add(User(username=data.username, secret=secret, role=role))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Username already registered")
    return {"username": data.username, "role": role}


def current_user(credentials: HTTPBasicCredentials = Depends(basic), db=Depends(get_db)):
    user = db.query(User).filter_by(username=credentials.username).first()
    if user:
        salt, expected = user.secret.split(":")
        if secrets.compare_digest(expected, digest(credentials.password, salt)):
            return user
    raise HTTPException(401, "Invalid login", headers={"WWW-Authenticate": "Basic"})


def admin(user=Depends(current_user)):
    if user.role != "admin":
        raise HTTPException(403, "Administrator required")
    return user
