# Система учёта лицензий программного обеспечения

Учебное приложение на Python и Django для учёта программ, сотрудников и выданных им лицензий.

## Назначение

Система позволяет просматривать каталог программ, сведения о получателях лицензий,
периоды действия и срочность продления. Консольная версия поддерживает добавление данных,
а веб-интерфейс предоставляет связанные списки и подробные карточки.

## Технологии

- Python 3.10+;
- Django 5.2 и Django Template Language;
- HTML5, CSS3, JavaScript и Bootstrap 5.3;
- JSON для хранения данных;
- pytest и flake8;
- Git.

## Предметная область

В проекте используются собственные Python-классы:

- `Program` — программа, разработчик и тип ПО;
- `User` — сотрудник, подразделение и должность;
- `License` — связь программы и сотрудника, ключ, период действия и статус.

Данные загружаются из `data/programs.json`, `data/users.json` и
`data/licenses.json`. На текущем этапе Django ORM не используется.

## Веб-интерфейс

| URL | Назначение |
| --- | --- |
| `/` | Главная страница и навигация |
| `/programs/` | Каталог программ |
| `/programs/<id>/` | Карточка программы и связанные лицензии |
| `/licenses/` | Реестр лицензий и сроки действия |
| `/licenses/<id>/` | Карточка лицензии и срочность продления |

Несуществующие объекты и маршруты возвращают HTTP 404 с пользовательским шаблоном.
Лицензионный ключ отображается только по последним четырём символам.

## Django-шаблоны

Общий каркас находится в `templates/base.html`. Он содержит блоки `title` и
`content`, подключает навигацию, стили, логотип, JavaScript и подвал. Страницы
приложений наследуют его через `{% extends "base.html" %}`.

Повторяющиеся компоненты вынесены во включаемые шаблоны:

- `templates/includes/navigation.html`;
- `programs/templates/programs/includes/program_card.html`;
- `licenses/templates/licenses/includes/license_status.html`.

Представления получают объекты из JSON, готовят словари контекста и вызывают
`render()`. Формирование HTML-строк и функция `page()` в веб-части больше не
используются. В шаблонах применяются:

- циклы `{% for %}` с веткой `{% empty %}`;
- условия `{% if %}` для найденных и отсутствующих объектов;
- фильтры `length`, `default`, `date` и `slice`;
- автоматическое HTML-экранирование;
- ссылки через `{% url %}`.

Приложения имеют пространства имён `homepage`, `programs` и `licenses`.

## Статические файлы

Ресурсы находятся в `homepage/static/homepage/`:

- `css/style.css` — собственное адаптивное оформление страниц, карточек и статусов;
- `js/main.js` — автоматический вывод текущего года в подвале;
- `img/logo.png` — графический логотип проекта.

Они подключаются в базовом шаблоне через `{% load static %}` и `{% static %}`.

## Структура веб-части

```text
license-management-system/
├── templates/
│   ├── includes/navigation.html
│   ├── 404.html
│   └── base.html
├── homepage/
│   ├── templates/homepage/index.html
│   ├── static/homepage/
│   │   ├── css/style.css
│   │   ├── img/logo.png
│   │   └── js/main.js
│   └── views.py
├── programs/
│   ├── templates/programs/
│   │   ├── includes/program_card.html
│   │   ├── program_detail.html
│   │   └── program_list.html
│   └── views.py
├── licenses/
│   ├── templates/licenses/
│   │   ├── includes/license_status.html
│   │   ├── license_detail.html
│   │   └── license_list.html
│   └── views.py
├── models/
├── data/
├── tests/
├── main.py
├── storage.py
└── manage.py
```

## Установка и запуск

Все команды выполняются из корня проекта.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

После запуска откройте <http://127.0.0.1:8000/>.

Консольная версия запускается командой:

```powershell
.\.venv\Scripts\python.exe main.py
```

## Проверка

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py findstatic homepage/img/logo.png
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m flake8 .
```

Тесты проверяют предметные классы, JSON-хранилище, страницы, переходы, статусы
ответов, экранирование HTML и отсутствие полного лицензионного ключа в выдаче.

## Текущее состояние и развитие

Практическая работа № 6 завершает перевод веб-интерфейса на Django Templates.
JSON-хранилище и консольный интерфейс сохранены. Формы Django, Django ORM и
операции создания, изменения и удаления через браузер пока не реализованы — они
относятся к следующим этапам развития проекта.
