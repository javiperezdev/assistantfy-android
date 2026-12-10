from uuid import UUID

from sqlmodel import Field, SQLModel

class Business(SQLModel, table=True):
    id: UUID = Field(unique=True, index=True, primary_key=True)
    name: str = Field(nullable=False, max_length=120)
    timezone: str = Field(default="Europe/Madrid", nullable=False, max_length=64)
