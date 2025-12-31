# Prueba Técnica Backend - FastAPI + PostgreSQL

API de gestión de tareas con autenticación JWT, construida con FastAPI, SQLAlchemy y PostgreSQL.

# 📋 Requisitos

- Python 3.11+
- Docker y Docker Compose
- Git

# 🚀 Instalación y ejecución

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/Yohann0011/fastapi-task-api.git
   cd fastapi-task-api

   Crear entorno virtual
    <!-- bash -->
    python -m venv venv
    # Windows (PowerShell)
    venv\Scripts\Activate.ps1
    # Linux/macOS
    source venv/bin/activate

# Instalar dependencias
    <!-- bash -->
    pip install -r requirements.txt

# Levantar base de datos con Docker
    <!-- bash -->
    docker compose up -d

# Aplicar migraciones
    <!-- bash -->
    alembic upgrade head
# Iniciar el servidor
    <!-- bash -->
    uvicorn app.main:app --reload

La API estará disponible en: http://localhost:8000

# 🔑 Credenciales iniciales
Email: admin@example.com
Contraseña: admin123

# 🔌 Endpoints
# Autenticación
POST /auth/login - Obtener token JWT
# Tareas (requieren token JWT)
POST /tasks - Crear tarea
GET /tasks - Listar tareas (con paginación: ?skip=0&limit=10)
GET /tasks/{id} - Obtener tarea por ID
PUT /tasks/{id} - Actualizar tarea
DELETE /tasks/{id} - Eliminar tarea
# Documentación
Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc
# 📝 Especificaciones técnicas
Framework: FastAPI
Base de datos: PostgreSQL (vía Docker)
ORM: SQLAlchemy
Migraciones: Alembic
Autenticación: JWT (HS256)
Validación: Pydantic v2
Seguridad: HTTP Bearer Token
# 🏷️ Valores permitidos
# Estado de tarea (status)
pending
in_progress
done


# 📦 Estructura del proyecto
fastapi-task-api/
├── app/
│   ├── api/
│   │   └── routers/
│   ├── core/          # Configuración y seguridad
│   ├── db/            # Conexión a base de datos
│   ├── models/        # Modelos SQLAlchemy
│   └── schemas/       # Esquemas Pydantic
├── alembic/           # Migraciones
├── docker-compose.yml # Configuración de PostgreSQL
├── requirements.txt   # Dependencias
└── README.md