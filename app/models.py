from pydantic import BaseModel, Field, ConfigDict


class MaterialCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120, description="Название материала")
    category: str = Field(..., min_length=1, max_length=80, description="Категория")
    unit: str = Field(..., min_length=1, max_length=20, description="Единица измерения")
    quantity: float = Field(..., ge=0, description="Количество на складе")
    location: str = Field(..., min_length=1, max_length=120, description="Место хранения")


class Material(MaterialCreate):
    id: int = Field(..., description="Уникальный идентификатор")


class MaterialResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    material: Material


class DeleteResponse(BaseModel):
    message: str
    material_id: int
