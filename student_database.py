# 4. Облік студентів з файлами

import json
import os


class Student:
    def __init__(self, name, age, grades):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        if not isinstance(age, int) or age <= 0:
            raise ValueError("Вік має бути додатним цілим числом")
        if not isinstance(grades, list) or not grades:
            raise ValueError("Оцінки мають бути непорожнім списком")
        if not all(isinstance(g, (int, float)) for g in grades):
            raise ValueError("Усі оцінки мають бути числами")

        self._name = name
        self._age = age
        self._grades = grades

    @property
    def name(self):
        return self._name

    @property
    def age(self):
        return self._age

    @property
    def grades(self):
        return self._grades

    def average_grade(self):
        return sum(self._grades) / len(self._grades)

    def print_info(self):
        print(f"  {self._name}, {self._age} р. | оцінки: {self._grades} | середня: {self.average_grade():.2f}")

    def to_dict(self):
        return {"name": self._name, "age": self._age, "grades": self._grades}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["age"], data["grades"])


class StudentDatabase:
    def __init__(self, filename="students.json"):
        self._filename = filename

    def add_student(self, student):
        students = self.read_students()
        students.append(student)
        with open(self._filename, "w", encoding="utf-8") as f:
            json.dump([s.to_dict() for s in students], f, ensure_ascii=False, indent=2)

    def read_students(self):
        try:
            with open(self._filename, "r", encoding="utf-8") as f:
                return [Student.from_dict(d) for d in json.load(f)]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def find_student(self, name):
        for student in self.read_students():
            if student.name.lower() == name.lower():
                return student
        return None
