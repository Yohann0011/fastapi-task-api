# from sqlalchemy import create_engine
# from app.core.config import settings

# engine = create_engine(settings.DATABASE_URL)
# connection = engine.connect()
# print("✅ ¡Conexión a PostgreSQL exitosa!")
# connection.close()

from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

print("Hash de 'admin123':", get_password_hash("admin123"))