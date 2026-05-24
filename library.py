
# 3. Класи Book та Library з перевантаженими операціями

class Book:
    _next_id = 1

    def __init__(self, title, author, pages):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Автор не може бути порожнім")
        if not isinstance(pages, int) or pages <= 0:
            raise ValueError("Кількість сторінок має бути додатним цілим числом")

        self._id = Book._next_id
        Book._next_id += 1
        self._title = title
        self._author = author
        self._pages = pages

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Назва не може бути порожньою")
        self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Автор не може бути порожнім")
        self._author = value

    @property
    def pages(self):
        return self._pages

    @pages.setter
    def pages(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Кількість сторінок має бути додатним цілим числом")
        self._pages = value

    def print_info(self):
        print(f"[ID: {self._id}] «{self._title}» — {self._author}, {self._pages} стор.")


class Library:
    def __init__(self):
        self._books = []

    # += додати книгу
    def __iadd__(self, book):
        if not isinstance(book, Book):
            raise TypeError("Можна додавати лише об'єкти Book")
        self._books.append(book)
        return self

    # -= видалити за ID
    def __isub__(self, book_id):
        if not isinstance(book_id, int):
            raise TypeError("ID має бути цілим числом")
        self._books = [b for b in self._books if b.id != book_id]
        return self

    def __len__(self):
        return len(self._books)

    def find_by_title(self, title):
        for book in self._books:
            if book.title.lower() == title.lower():
                return book
        return None

    def print_all(self):
        if not self._books:
            print("  Бібліотека порожня")
        else:
            for book in self._books:
                book.print_info()
