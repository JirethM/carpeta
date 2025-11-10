from pydantic import BaseModel, EmailStr

# --- Esquema para CREAR un usuario (lo que manda Volley) ---
class UserCreate(BaseModel):
    nombre: str
    email: EmailStr  # Valida que sea un email
    password: str

# --- Esquema para INICIAR SESIÓN ---
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# --- Esquema para RESPONDER (lo que FastAPI le manda a Volley) ---
class UserDisplay(BaseModel):
    id: int
    nombre: str
    email: EmailStr

    class Config:
        from_attributes = True