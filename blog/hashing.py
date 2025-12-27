from passlib.context import CryptContext
import hashlib

pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")

class Hash():
    def bcrypt(password: str):
        sha = hashlib.sha256(password.encode()).hexdigest()
        return pwd_cxt.hash(sha)

    def verify(hashed_password,plain_password):
        sha = hashlib.sha256(plain_password.encode("utf-8")).hexdigest()
        return pwd_cxt.verify(sha, hashed_password)