
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

from app.models import Material, MaterialCreate, DeleteResponse


app = FastAPI(
    title="Railway Warehouse Materials API",
    description=(
        "REST API для учета материалов и остатков на складе "
        "железнодорожного предприятия."
    ),
    version="1.0.0",
)

materials = {
    1: Material(
        id=1,
        name="Подшипник",
        category="Запасные части",
        unit="шт.",
        quantity=25,
        location="Стеллаж A-1",
    ),
    2: Material(
        id=2,
        name="Моторное масло",
        category="Смазочные материалы",
        unit="л",
        quantity=80,
        location="Склад B-2",
    ),
}
next_id = 3


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={
            "detail": "Некорректные данные",
            "errors": jsonable_encoder(exc.errors()),
        },
    )


@app.get(
    "/api/v1/materials/",
    response_model=list[Material],
    summary="Получить список материалов",
)
def get_materials():
    return list(materials.values())


@app.get(
    "/api/v1/materials/{material_id}",
    response_model=Material,
    summary="Получить материал по ID",
)
def get_material(material_id: int):
    material = materials.get(material_id)
    if material is None:
        raise HTTPException(
            status_code=404,
            detail="Материал не найден",
        )
    return material


@app.post(
    "/api/v1/materials/",
    response_model=Material,
    status_code=201,
    summary="Создать материал",
)
def create_material(data: MaterialCreate):
    global next_id
    material = Material(id=next_id, **data.model_dump())
    materials[next_id] = material
    next_id += 1
    return material


@app.delete(
    "/api/v1/materials/{material_id}",
    response_model=DeleteResponse,
    summary="Удалить материал",
)
def delete_material(material_id: int):
    if material_id not in materials:
        raise HTTPException(
            status_code=404,
            detail="Материал не найден",
        )
    del materials[material_id]
    return DeleteResponse(
        message="Материал удален",
        material_id=material_id,
    )
