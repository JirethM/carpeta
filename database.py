from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# 1. Esta es la URL a nuestra base de datos SQLite.
#    El archivo "citas.db" se creará automáticamente en tu carpeta.
DATABASE_URL = "sqlite:///./citas.db"

# 2. Configuración estándar de SQLAlchemy
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()