from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Gordo Friki API",
    description="Backend para el sistema Full-Stack de Gordo Friki",
    version="1.0.0"
)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Permitir todo para desarrollo, ajustar en prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "¡Bienvenido a la API de Gordo Friki!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
