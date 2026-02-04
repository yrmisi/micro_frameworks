# 🚀 Framework Hello World Demo

Этот проект демонстрирует минимальные "Hello World" API на **Django**, **FastAPI** и **Litestar** с управлением зависимостями через **uv**. Идеально для сравнения фреймворков backend Python! 🐍⚡

## ✨ Особенности
- 🎯 Три фреймворка в одном проекте: Django ASGI, FastAPI, Litestar
- 📦 Зависимости через uv (pyproject.toml + uv.lock)
- 🏃‍♂️ **Все проекты запускаются через uvicorn на разных портах**
- 🐳 Python 3.14 совместимость

## 📁 Структура проекта
```text
├── pyproject.toml    # 📋 Все зависимости
├── uv.lock           # 🔒 Lock-файл
├── django-hello-world/  # 🐍 Django ASGI (порт 8001)
│   ├── app.py
│   └── pyproject.toml
├── fastapi-hello-world/ # ⚡ FastAPI (порт 8002)
│   ├── app.py
│   └── pyproject.toml
└── litestar-hello-world/ # ⭐ Litestar (порт 8003)
    ├── app.py
    └── pyproject.toml
```

## 🚀 Быстрый старт

```bash
# Клонируем и устанавливаем
git clone git@github.com:yrmisi/micro_frameworks.git && cd micro_frameworks
uv sync

# 🔥 Запуск ВСЕХ проектов одновременно через uvicorn:
uv run --directory django-hello-world uvicorn app:app --port 8001 --reload
uv run --directory fastapi-hello-world uvicorn app:app --port 8002 --reload
uv run --directory litestar-hello-world uvicorn app:app --port 8003 --reload
```

**🌐 Порты по умолчанию:**
- **Django**: http://localhost:8001/?name=🚀
- **FastAPI**: http://localhost:8002/?name=🚀
- **Litestar**: http://localhost:8003/?name=🚀

## 🌐 Тестирование API

Все эндпоинты возвращают:
```json
{
  "message": "Hello, Universe! 🌌",
  "source": "Django/FastAPI/Litestar-Hello-World"
}
```
шутка 🤡

```json
{
  "message": "Hello, World!",
  "source": "Django/FastAPI/Litestar-Hello-World"
}
```

**Пример запроса:** `http://localhost:8001/?name=Tiger` 👈 Django

## 🔧 Разработка

```bash
# Добавляем зависимость
uv add "fastapi[standard]" litestar django uvicorn[standard]

# Обновляем конкретный пакет
uv add --upgrade-package fastapi --directory fastapi-hello-world

# Тесты
uv run pytest

# Форматирование
uv run ruff check --fix
```

## 📊 Сравнение фреймворков

| Фреймворк | Порт | Код строк | Запуск | Особенности |
|-----------|------|-----------|--------|-------------|
| **Django** | 8001 | 25 | `uvicorn app:app --port 8001` | ASGIHandler, settings |
| **FastAPI**| 8002 | 8  | `uvicorn app:app --port 8002` | Декораторы, Pydantic |
| **Litestar**| 8003 | 10 | `uvicorn app:app --port 8003` | Асинхронные хендлеры |


## 🤝 Вклад в проект

1. Форкни репозиторий 🌟
2. Создай фичу ветку `git checkout -b feature/emoji-support`
3. Зафиксируй изменения `git commit -m "✨ Добавлены порты 8001-8003"`
4. Пуш в ветку `git push origin feature/emoji-support`
5. Открой Pull Request 🎉

## 📄 Лицензия

MIT License - используй свободно! 🚀

```text
© 2026 Framework Hello World Demo
Сделано с ❤️ для Python-разработчиков
```

***
