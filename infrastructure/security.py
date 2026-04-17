import hashlib
import os
from cryptography.fernet import Fernet


def _get_key_path() -> str:
    app_data = os.environ.get("APPDATA", os.path.expanduser("~"))
    app_dir = os.path.join(app_data, "TeamsBotAutomator")
    os.makedirs(app_dir, exist_ok=True)
    return os.path.join(app_dir, "secret.key")


class SecurityUtil:
    _fernet = None

    @classmethod
    def _initialize(cls):
        key_path = _get_key_path()
        if not os.path.exists(key_path):
            key = Fernet.generate_key()
            with open(key_path, "wb") as f:
                f.write(key)
        else:
            with open(key_path, "rb") as f:
                key = f.read()
        cls._fernet = Fernet(key)

    @staticmethod
    def hash_string(data: str) -> str:
        return hashlib.sha256(data.encode('utf-8')).hexdigest()

    @classmethod
    def encrypt(cls, data: str) -> str:
        if cls._fernet is None:
            cls._initialize()
        return cls._fernet.encrypt(data.encode('utf-8')).decode('utf-8')

    @classmethod
    def decrypt(cls, data: str) -> str:
        if cls._fernet is None:
            cls._initialize()
        return cls._fernet.decrypt(data.encode('utf-8')).decode('utf-8')
