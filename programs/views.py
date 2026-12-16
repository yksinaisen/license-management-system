from html import escape

from django.http import HttpResponse
from django.urls import reverse

from homepage.views import page
from licenses.data import read_licenses, read_programs
from models.programs import get_program_by_id


def programs(request):
    items = ""
    for program in read_programs():
        url = reverse("program_detail", args=[program.id])
        items += f"""
            <li class="list-group-item">
                <a class="fs-5 fw-semibold" href="{url}">{escape(program.name)}</a>
                <div>{escape(program.vendor)} · {escape(program.program_type)}</div>
            </li>
        """
    if not items:
        items = '<li class="list-group-item">Список программ пуст.</li>'
    content = f'<h1>Программы</h1><ul class="list-group">{items}</ul>'
    return HttpResponse(page("Программы", content))


def program_detail(request, program_id):
    catalog = read_programs()
    program = get_program_by_id(catalog, program_id)
    back = f'<a href="{reverse("programs")}">Все программы</a>'
    if program is None:
        title = "Программа не найдена"
        return HttpResponse(page(title, f"<h1>{title}</h1>{back}"), status=404)

    items = ""
    for lic in read_licenses(catalog):
        if lic.program.id == program.id:
            url = reverse("license_detail", args=[lic.id])
            items += f"""
                <li><a href="{url}">№ {lic.id} · {escape(lic.user.full_name)}</a>
                    — до {lic.end_date:%d.%m.%Y}</li>
            """
    if not items:
        items = "<li>Лицензии ещё не выдавались.</li>"
    content = f"""
        <h1>{escape(program.name)}</h1>
        <dl>
            <dt>Разработчик</dt><dd>{escape(program.vendor)}</dd>
            <dt>Тип ПО</dt><dd>{escape(program.program_type)}</dd>
        </dl>
        <h2 class="h4">Выданные лицензии</h2>
        <ul>{items}</ul>
        {back}
    """
    return HttpResponse(page(program.name, content))
