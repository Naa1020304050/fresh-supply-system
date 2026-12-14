from datetime import datetime, timezone
from pydantic import BaseModel, ConfigDict, Field, FiniteFloat, field_validator


class ProductCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    sku: str = Field(min_length=1)
    name: str = Field(min_length=1)
    category: str = Field(min_length=1)
    quantity: int = Field(strict=True, ge=0, le=2147483647)
    max_temperature: FiniteFloat
    expiry_date: datetime

    @field_validator("expiry_date")
    @classmethod
    def utc(cls, value):
        return value.astimezone(timezone.utc).replace(tzinfo=None) if value.tzinfo else value
