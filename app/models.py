
from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    field_validator,
)


class MaterialCreate(BaseModel):
    name: str = Field(
        ...,
        min_length=1,
        max_length=120,
        description="Название материала",
    )
    category: str = Field(
        ...,
        min_length=1,
        max_length=80,
        description="Категория",
    )
    unit: str = Field(
        ...,
        min_length=1,
        max_length=20,
        description="Единица измерения",
    )
    quantity: float = Field(
        ...,
        ge=0,
        description="Количество на складе",
    )
    location: str = Field(
        ...,
        min_length=1,
        max_length=120,
        description="Место хранения",
    )

    @field_validator("name", "category", "unit", "location")
    @classmethod
    def strip_and_reject_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Поле не должно быть пустым")
        return value


class Material(MaterialCreate):
    id: int = Field(
        ...,
        description="Уникальный идентификатор",
    )


class MaterialResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    material: Material


class DeleteResponse(BaseModel):
    message: str
    material_id: int
