from pydantic import BaseModel, ConfigDict, Field


class ShipmentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    product_id: int = Field(strict=True, gt=0, le=2147483647)
    quantity: int = Field(strict=True, gt=0, le=2147483647)
    destination: str = Field(min_length=1, max_length=200)
