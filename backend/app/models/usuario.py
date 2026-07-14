import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID

from app.db.session import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False, index=True)
    hash_pwd = Column(String, nullable=False)
    nombre = Column(String, nullable=False)
    mfa_secret = Column(String, nullable=True)
    estado = Column(String, default="activo")
    creado_en = Column(DateTime, default=datetime.utcnow)
