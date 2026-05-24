# 1. Створіть клас Book, який має такі властивості:
# - назва книги
# - автор книги
# - кількість сторінок
# Додайте методи:
# -аксесори(властивості)
# -метод, який виводить інформацію про книгу
# -метод, який повертає True, якщо кількість сторінок більша за 300, інакше False.

class Book:
    def __init__(self, title, author, pages):
        if not title or not isinstance(title, str):
            raise ValueError("Invalid title")

        if not author or not isinstance(author, str):
            raise ValueError("Invalid author")

        if not isinstance(pages, int) or pages <= 0:
            raise ValueError("Pages must be a positive integer")

        self._title = title
        self._author = author
        self._pages = pages

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("Invalid title")
        self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("Invalid author")
        self._author = value

    @property
    def pages(self):
        return self._pages

    @pages.setter
    def pages(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Pages must be a positive integer")
        self._pages = value

    def print_info(self):
        print(f"Title: {self._title}, Author: {self._author}, Pages: {self._pages}")

    def is_long_book(self):
        return self._pages > 300