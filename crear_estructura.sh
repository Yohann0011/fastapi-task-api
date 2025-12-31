#!/bin/bash

# Directorio base del proyecto
PROYECTO="."

# Crear carpeta app y subcarpetas
mkdir -p "$PROYECTO/app/api/routers"
mkdir -p "$PROYECTO/app/core"
mkdir -p "$PROYECTO/app/db"
mkdir -p "$PROYECTO/app/models"
mkdir -p "$PROYECTO/app/schemas"
mkdir -p "$PROYECTO/app/services"

# Crear archivos __init__.py en cada carpeta
touch "$PROYECTO/app/__init__.py"
touch "$PROYECTO/app/api/__init__.py"
touch "$PROYECTO/app/api/routers/__init__.py"
touch "$PROYECTO/app/core/__init__.py"
touch "$PROYECTO/app/db/__init__.py"
touch "$PROYECTO/app/models/__init__.py"
touch "$PROYECTO/app/schemas/__init__.py"
touch "$PROYECTO/app/services/__init__.py"

# Crear archivos principales vacíos (puedes rellenarlos después)
touch "$PROYECTO/app/main.py"
touch "$PROYECTO/app/api/routers/auth.py"
touch "$PROYECTO/app/api/routers/tasks.py"
touch "$PROYECTO/app/core/config.py"
touch "$PROYECTO/app/core/security.py"
touch "$PROYECTO/app/db/base.py"
touch "$PROYECTO/app/db/session.py"
touch "$PROYECTO/app/models/user.py"
touch "$PROYECTO/app/models/task.py"
touch "$PROYECTO/app/schemas/user.py"
touch "$PROYECTO/app/schemas/task.py"
touch "$PROYECTO/app/schemas/token.py"

# Archivos raíz
touch "$PROYECTO/.env"
touch "$PROYECTO/README.md"
touch "$PROYECTO/docker-compose.yml"
touch "$PROYECTO/alembic.ini"

echo "✅ Estructura del proyecto creada con éxito."
echo "📁 Carpeta 'app' y submódulos generados."
echo "📄 Archivos base creados (vacíos, listos para editar)."