from sqlalchemy import Column, Integer, String
from database import Base  # Importamos 'Base' desde database.py

# Este es tu modelo de la tabla 'usuarios'
class User(Base):
    __tablename__ = "usuarios"  # Nombre de la tabla

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    nombre = Column(String)
    password_hash = Column(String) # Guardaremos la contraseña encriptada