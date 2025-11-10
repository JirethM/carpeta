from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

# Importamos todo desde nuestros otros archivos
import models, schemas, database
from database import SessionLocal, engine

# Importamos la librería de encriptación
from passlib.context import CryptContext

# 1. Crea la tabla en la BD (si no existe)
models.Base.metadata.create_all(bind=engine)

# 2. Crea la aplicación FastAPI
app = FastAPI()

# 3. Configura la encriptación
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 4. Función de "Dependencia" para la BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- 5. ENDPOINT PARA REGISTRAR UN USUARIO ---
@app.post("/registrar", response_model=schemas.UserDisplay)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    
    # Verificamos si el email ya existe
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="El email ya está registrado")

    # Encriptamos la contraseña
    hashed_password = pwd_context.hash(user.password)
    
    # Creamos el nuevo usuario
    new_user = models.User(
        nombre=user.nombre,
        email=user.email,
        password_hash=hashed_password # Guardamos el HASH, no el password
    )
    
    # Guardamos en la Base de Datos
    db.add(new_user)
    db.commit()
    db.refresh(new_user) # Refresca para obtener el ID
    
    return new_user

# --- 6. ENDPOINT PARA INICIAR SESIÓN ---
@app.post("/login")
def login_user(request: schemas.UserLogin, db: Session = Depends(get_db)):
    
    # 1. Buscamos al usuario por email
    user = db.query(models.User).filter(models.User.email == request.email).first()
    
    # 2. Si no existe o la contraseña es incorrecta, da error
    if not user or not pwd_context.verify(request.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos"
        )
    
    # 3. Si todo es correcto, lo dejamos pasar
    # (Devolvemos sus datos, pero sin la contraseña)
    return {
        "id": user.id,
        "nombre": user.nombre,
        "email": user.email,
        "message": "Login exitoso"
    }