from sqlmodel import Field, SQLModel


class Driver(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, nullable=False)
    first_name: str = Field(unique=True, nullable=False)
    last_name: str
    number: int
    nationality: str
    bio: str | None
    password: str = Field(nullable=False)
    avatar: str | None
