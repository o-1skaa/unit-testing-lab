# Unit Testing Lab

Лабораторная работа по модульному тестированию Python-приложения с использованием `pytest` и `pytest-cov`.

## Описание проекта

Проект представляет собой систему управления складскими запасами.

Основные компоненты:
- `Item` — класс товара.
- `Inventory` — класс управления складом.
- `UnknownItemError` — исключение при обращении к отсутствующему товару.
- `OutOfStockError` — исключение при недостаточном количестве товара.

## Структура проекта

```text
unit-testing-lab/
├── src/
│   ├── __init__.py
│   └── inventory.py
├── tests/
│   ├── __init__.py
│   └── test_inventory.py
├── .coveragerc
├── .gitignore
├── pytest.ini
├── requirements.txt
├── coverage.xml
├── coverage-report.png
└── README.md
```

## Установка и запуск

Создание виртуального окружения:

```bash
python3 -m venv .venv
```

Активация:

```bash
source .venv/bin/activate
```

Установка зависимостей:

```bash
pip install -r requirements.txt
```

Запуск тестов:

```bash
pytest
```

## Тестирование

Для проверки приложения использованы:
- `pytest.fixture` — подготовка тестовых данных.
- `pytest.mark.parametrize` — параметризованное тестирование.
- `pytest.raises` — проверка ожидаемых исключений.
- `pytest.approx` — сравнение чисел с плавающей точкой.

Всего реализовано **29 тестовых случаев**.

Проверяются позитивные, негативные и граничные сценарии работы приложения.

## Покрытие кода

Для проверки покрытия используется `pytest-cov`.

Команда:

```bash
pytest --cov=src --cov-report=term-missing --cov-branch
```

Результаты тестирования:

- Успешно пройдено: 29 тестов.
- Покрытие строк кода: 100%.
- Покрытие ветвлений: 100%.
- Непокрытые строки: отсутствуют.

Для создания XML-отчёта:

```bash
pytest --cov=src --cov-report=xml --cov-branch --cov-fail-under=85
```

Для создания HTML-отчёта:

```bash
pytest --cov=src --cov-report=html --cov-branch
```

Открытие HTML-отчёта:

```bash
xdg-open htmlcov/index.html
```

### Скриншот покрытия

![HTML Coverage Report](coverage-report.png)

## Используемые технологии

- Python
- pytest
- pytest-cov
