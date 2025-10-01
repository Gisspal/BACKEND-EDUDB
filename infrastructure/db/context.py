from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Configuración de la base de datos
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://usuario:contraseña@localhost:5432/nombre_bd"
)

# Agregar configuración de encoding
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Para debugging
    pool_pre_ping=True,
    connect_args={
        "client_encoding": "utf8",
        "application_name": "course_management_api"
    }
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()