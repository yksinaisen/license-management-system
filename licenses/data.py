from django.conf import settings

from storage import load_licenses, load_programs, load_users


def read_programs():
    return load_programs(str(settings.BASE_DIR / "data/programs.json"))


def read_licenses(programs):
    data = settings.BASE_DIR / "data"
    users = load_users(str(data / "users.json"))
    return load_licenses(str(data / "licenses.json"), programs, users)
