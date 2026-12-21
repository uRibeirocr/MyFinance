import uuid

from sqlalchemy import String, Text, DateTime, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class User(Base):
    __tablename__ = "users"

id: Mapped[uuid.UUID] = mapped_column(
    Uuid(as_uuid=True),
    primary_key=True,
    default=uuid.uuid4,
    server_default=func.gen_random_uuid()
)

name: Mapped[str] = mapped_column(
    String(100),
    nullable=False
)

email : Mapped[str] = mapped_column(
    String(150),
    unique=True,
    nullable=False
)

password_hash: Mapped[str] = mapped_column(
    Text,
    nullable=False
)
