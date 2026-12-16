from html import escape

from django.http import HttpResponse
from django.urls import reverse
from django.utils.timezone import localdate

from homepage.views import page
from models.licenses import find_license_by_id
from .data import read_licenses, read_programs


def period_badge(lic, today):
    period = lic.check_license_period(today)
    color = "success"
    if today < lic.start_date:
        color = "secondary"
    elif lic.calculate_days_left(today) < 0:
        color = "danger"
    return f'<span class="badge text-bg-{color}">{escape(period)}</span>'


def licenses(request):
    today = localdate()
    rows = ""
    for lic in read_licenses(read_programs()):
        url = reverse("license_detail", args=[lic.id])
        rows += f"""
            <tr>
                <th scope="row"><a href="{url}">№ {lic.id} · {escape(lic.program.name)}</a></th>
                <td>{escape(lic.user.full_name)}</td>
                <td>{lic.end_date:%d.%m.%Y}</td>
                <td>{period_badge(lic, today)}</td>
            </tr>
        """
    if not rows:
        rows = '<tr><td colspan="4">Список лицензий пуст.</td></tr>'
    content = f"""
        <h1>Лицензии</h1>
        <div class="table-responsive">
            <table class="table table-hover align-middle">
                <thead><tr>
                    <th>Лицензия и программа</th><th>Сотрудник</th>
                    <th>Действует до</th><th>Срок на {today:%d.%m.%Y}</th>
                </tr></thead>
                <tbody>{rows}</tbody>
            </table>
        </div>
    """
    return HttpResponse(page("Лицензии", content))


def license_detail(request, license_id):
    lic = find_license_by_id(read_licenses(read_programs()), license_id)
    back = f'<a href="{reverse("licenses")}">Все лицензии</a>'
    if lic is None:
        title = "Лицензия не найдена"
        return HttpResponse(page(title, f"<h1>{title}</h1>{back}"), status=404)

    today = localdate()
    days = lic.calculate_days_left(today)
    label = "Дней просрочки" if days < 0 else "Осталось дней"
    program_url = reverse("program_detail", args=[lic.program.id])
    title = f"Лицензия № {lic.id}"
    content = f"""
        <h1>{title}</h1>
        <dl class="row">
            <dt class="col-sm-4">Программа</dt>
            <dd class="col-sm-8"><a href="{program_url}">{escape(lic.program.name)}</a></dd>
            <dt class="col-sm-4">Сотрудник</dt>
            <dd class="col-sm-8">{escape(lic.user.full_name)}<br>
                {escape(lic.user.position)} · {escape(lic.user.department)}</dd>
            <dt class="col-sm-4">Ключ</dt>
            <dd class="col-sm-8"><code>••••-{escape(lic.license_key[-4:])}</code></dd>
            <dt class="col-sm-4">Статус в реестре</dt>
            <dd class="col-sm-8">{escape(lic.status)}</dd>
            <dt class="col-sm-4">Период действия</dt>
            <dd class="col-sm-8">{lic.start_date:%d.%m.%Y} — {lic.end_date:%d.%m.%Y}</dd>
            <dt class="col-sm-4">{label}</dt>
            <dd class="col-sm-8">{abs(days)}</dd>
        </dl>
        <p>{period_badge(lic, today)}</p>
        <p>{escape(lic.get_renewal_urgency(today))}</p>
        {back}
    """
    return HttpResponse(page(title, content))
