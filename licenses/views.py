from django.shortcuts import render
from django.utils.timezone import localdate

from models.licenses import find_license_by_id

from .data import read_licenses, read_programs


def license_presentation(license_item, today):
    days_left = license_item.calculate_days_left(today)
    if today < license_item.start_date:
        badge_color = "secondary"
    elif days_left < 0:
        badge_color = "danger"
    else:
        badge_color = "success"
    return {
        "item": license_item,
        "period": license_item.check_license_period(today),
        "badge_color": badge_color,
        "days": abs(days_left),
        "days_label": "Дней просрочки" if days_left < 0 else "Осталось дней",
        "urgency": license_item.get_renewal_urgency(today),
    }


def licenses(request):
    today = localdate()
    items = read_licenses(read_programs())
    context = {
        "licenses": [license_presentation(item, today) for item in items],
        "today": today,
    }
    return render(request, "licenses/license_list.html", context)


def license_detail(request, license_id):
    license_item = find_license_by_id(read_licenses(read_programs()), license_id)
    context = {
        "license": (
            license_presentation(license_item, localdate())
            if license_item is not None else None
        ),
    }
    return render(
        request,
        "licenses/license_detail.html",
        context,
        status=404 if license_item is None else 200,
    )
