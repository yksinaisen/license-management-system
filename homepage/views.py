from html import escape

from django.http import HttpResponse
from django.urls import reverse


def page(title, content):
    bootstrap = "https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{escape(title)} — Учёт лицензий ПО</title>
    <link rel="stylesheet" href="{bootstrap}">
    <style>
        body {{ background: #f3f6fa; color: #172941; font-family: system-ui, sans-serif; }}
        header {{ background: #142a47; }}
        .container {{ max-width: 960px; margin: auto; padding: 1rem; }}
        .nav a {{ display: inline-block; color: white; padding: .5rem .8rem; }}
        .nav a:hover, .nav a:focus {{ color: #95e9db; }}
        main.container {{ margin-top: 2rem; overflow-wrap: anywhere; }}
        h1 {{ font-weight: 700; margin-bottom: 1.5rem; }}
        .panel {{ padding: clamp(1rem, 4vw, 3rem); background: white;
                  border-radius: 1rem; border-top: 5px solid #168678; }}
        .list-group-item {{ padding: 1.2rem; }}
        dt {{ color: #50627a; }}
        dd {{ margin-bottom: 1rem; }}
    </style>
</head>
<body>
    <header>
        <nav class="container nav" aria-label="Основное меню">
            <a class="nav-link" href="{reverse('index')}">Главная</a>
            <a class="nav-link" href="{reverse('programs')}">Программы</a>
            <a class="nav-link" href="{reverse('licenses')}">Лицензии</a>
        </nav>
    </header>
    <main class="container"><div class="panel">{content}</div></main>
</body>
</html>"""


def index(request):
    content = f"""
        <h1 class="display-4 fw-bold">Учёт лицензий ПО</h1>
        <p class="lead">Узнайте, кому выдана лицензия и когда её нужно продлить.</p>
        <div class="d-flex flex-wrap gap-2 mt-4">
            <a href="{reverse('programs')}" class="btn btn-outline-primary">Каталог программ</a>
            <a href="{reverse('licenses')}" class="btn btn-primary">Выданные лицензии</a>
        </div>
    """
    return HttpResponse(page("Главная", content))


def page_not_found(request, exception):
    content = f"""
        <h1>404 — Страница не найдена</h1>
        <p>Проверьте адрес или выберите раздел в меню.</p>
        <a href="{reverse('index')}" class="btn btn-primary">На главную</a>
    """
    return HttpResponse(page("Страница не найдена", content), status=404)
