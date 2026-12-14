from pydantic import BaseModel, Field, SecretStr


class Registration(BaseModel):
    username: str = Field(pattern=r"^[a-zA-Z0-9_-]{3,40}$")
    password: SecretStr = Field(min_length=8, max_length=128)
