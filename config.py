import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "clave_temporal")
    DB_HOST = os.getenv("DB_HOST","localhost")
    DB_NAME = os.getenv("DB_NAME","sistema_login_db")
    DB_PORT = os.getenv("DB_PORT","3307")
    DB_USER = os.getenv("DB_USER","root")
    DB_PASSWORD = os.getenv("DB_PASSWORD","")
