"""Программа и операции с коллекцией."""


class Program:
    def __init__(self, program_id: int, name: str, vendor: str, program_type: str) -> None:
        self.id = program_id
        self.name = name
        self.vendor = vendor
        self.program_type = program_type

    def __str__(self) -> str:
        return f"{self.id}. {self.name} | {self.vendor} | {self.program_type}"

    def matches(self, query: str) -> bool:
        return query.casefold() in self.name.casefold()

    def to_dict(self) -> dict[str, int | str]:
        return {
            "id": self.id,
            "name": self.name,
            "vendor": self.vendor,
            "type": self.program_type,
        }


def add_program(programs: list[Program], name: str, vendor: str, program_type: str,
                new_id: int) -> Program:
    program = Program(new_id, name, vendor, program_type)
    programs.append(program)
    return program


def find_program(programs: list[Program], query: str) -> list[Program]:
    return [item for item in programs if item.matches(query)]


def get_program_by_id(programs: list[Program], program_id: int) -> Program | None:
    return next((item for item in programs if item.id == program_id), None)


def list_programs(programs: list[Program]) -> None:
    if not programs:
        print("Список программ пуст.")
    for program in programs:
        print(program)
