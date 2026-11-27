# REST API складского учета материалов железнодорожного предприятия

Учебный REST API на FastAPI. Предметная область основана на предоставленных IDEF0-диаграммах процессов приемки, выдачи и контроля складских остатков.

## Сущность Material
- `id` — идентификатор (integer)
- `name` — название (string)
- `category` — категория (string)
- `unit` — единица измерения (string)
- `quantity` — количество (number, неотрицательное)
- `location` — место хранения (string)

## Запуск локально
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Swagger: http://127.0.0.1:8000/docs

## Запуск Docker
```bash
docker compose up -d --build
```
Остановка:
```bash
docker compose down
```

## API
- `GET /api/v1/materials/` — список (200)
- `GET /api/v1/materials/{material_id}` — материал (200), отсутствующий (404)
- `POST /api/v1/materials/` — создание (201), невалидные данные (400)
- `DELETE /api/v1/materials/{material_id}` — удаление (200), отсутствующий (404)

## Проверки
```bash
pytest -q
flake8 app tests --max-line-length=100
```
CI запускается при push в `main` и Pull Request в `main`: линтинг, тесты, сборка Docker.
