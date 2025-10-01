from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv()

from infrastructure.db.context import Base, engine
# IMPORTANTE: Importar todos los modelos para que SQLAlchemy los reconozca
from infrastructure.db.student_model import StudentDB  # ← Agregar esta línea
from api.routes.users import router as users_router
from api.routes.students import router as students_router
from api.routes.courses import router as courses_router
from api.routes.units import router as units_router
from api.routes.weeks import router as weeks_router
from api.routes.sessions import router as sessions_router


API_PREFIX = "/api"

# Configuración personalizada de Swagger
app = FastAPI(
    title="Course Management API",
    description="""
    ## API para Gestión de Cursos

    Esta API permite gestionar:
    * **Usuarios** - Gestión de profesores y administradores
    * **Estudiantes** - CRUD de estudiantes
    * **Cursos** - Creación y gestión de cursos
    * **Unidades** - Organización de contenido por unidades
    * **Semanas** - Planificación semanal
    * **Sesiones** - Sesiones individuales de clase

    ### Características
    - Autenticación basada en roles
    - Relaciones Many-to-Many entre cursos y estudiantes
    - Estructura jerárquica: Curso → Unidad → Semana → Sesión
    """,
    version="1.0.0",
    terms_of_service="http://localhost:8000/terms/",
    contact={
        "name": "Equipo de Desarrollo",
        "url": "http://localhost:8000/contact/",
        "email": "dev@coursemanagement.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    # URLs personalizadas para Swagger
    docs_url="/docs",  # URL de Swagger UI (por defecto)
    redoc_url="/redoc",  # URL de ReDoc (documentación alternativa)
    openapi_url="/openapi.json",  # URL del esquema OpenAPI
    # swagger_ui_parameters={"defaultModelsExpandDepth": -1}  # Ocultar modelos por defecto
)

# CORS para tu Next.js en localhost
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Crear tablas (en prod usa Alembic)
try:
    Base.metadata.create_all(bind=engine)
except Exception as e:
    print(f"Error creando tablas: {e}")
    # En desarrollo, puedes comentar esta línea temporalmente

# Rutas con tags para organizar en Swagger
app.include_router(users_router, prefix=API_PREFIX, tags=["Usuarios"])
app.include_router(students_router, prefix=API_PREFIX, tags=["Estudiantes"])
app.include_router(courses_router, prefix=API_PREFIX, tags=["Cursos"])
app.include_router(units_router, prefix=API_PREFIX, tags=["Unidades"])
app.include_router(weeks_router, prefix=API_PREFIX, tags=["Semanas"])
app.include_router(sessions_router, prefix=API_PREFIX, tags=["Sesiones"])

@app.get("/", tags=["Root"], summary="Endpoint de bienvenida")
def read_root():
    """
    Endpoint de bienvenida que retorna información básica de la API.
    
    Returns:
        dict: Mensaje de bienvenida y prefijo de la API
    """
    return {"message": "Hello, FastAPI!", "prefix": API_PREFIX}

@app.get("/health", tags=["Health"], summary="Health Check")
def health_check():
    """
    Endpoint para verificar el estado de la API.
    
    Returns:
        dict: Estado de la API
    """
    return {"status": "healthy", "version": "1.0.0"}