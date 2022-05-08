"""Examples of classes, inheritance, composition, and data classes."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Address:
    street: str
    city: str
    state: str
    postal_code: str

    def __post_init__(self):
        for name, value in self.__dict__.items():
            if not value.strip():
                raise ValueError(f"{name} is required")


class Person:
    def __init__(self, name, email, address=None):
        self.name = name
        self.email = email
        self.address = address

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("name is required")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        normalized = value.strip().lower()
        if "@" not in normalized:
            raise ValueError("email is invalid")
        self._email = normalized

    def label(self):
        return f"{self.name} <{self.email}>"


class Student(Person):
    def __init__(self, name, email, student_id, address=None):
        super().__init__(name, email, address)
        if not student_id:
            raise ValueError("student_id is required")
        self.student_id = str(student_id)

    def label(self):
        return f"{super().label()} [{self.student_id}]"


@dataclass
class Course:
    code: str
    title: str
    students: list[Student] = field(default_factory=list)

    def enroll(self, student):
        if student not in self.students:
            self.students.append(student)

    def roster(self):
        return sorted((student.label() for student in self.students), key=str.lower)
