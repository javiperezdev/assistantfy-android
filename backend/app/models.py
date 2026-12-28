from uuid import UUID

from sqlmodel import Field, SQLModel


class Business(SQLModel, table=True):
    id: UUID = Field(primary_key=True, foreign_key="auth.users.id")
    name: str = Field(nullable=False, max_length=120)
    timezone: str = Field(default="Europe/Madrid", nullable=False, max_length=64)

