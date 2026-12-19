from django.shortcuts import render

from licenses.data import read_licenses, read_programs
from models.programs import get_program_by_id


def programs(request):
    programs_list = read_programs()
    return render(request, "programs/program_list.html", {"programs": programs_list})


def program_detail(request, program_id):
    programs_list = read_programs()
    program = get_program_by_id(programs_list, program_id)
    program_licenses = []
    if program is not None:
        program_licenses = [
            item for item in read_licenses(programs_list)
            if item.program.id == program.id
        ]
    return render(
        request,
        "programs/program_detail.html",
        {"program": program, "licenses": program_licenses},
        status=404 if program is None else 200,
    )
