"""Объектная модель системы учёта лицензий ПО."""
from .programs import Program
from .users import User
from .licenses import License

__all__ = ["Program", "User", "License"]
