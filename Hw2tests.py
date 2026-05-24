import os

from book import Book
from cache_decorator import CacheDecorator
from library import Book as LibBook, Library
from student_database import Student, StudentDatabase


# ─── ЗАВДАННЯ 1: Book ─────────────────────────────────────────────────────────

def test_task1_book():
    print("\n=== Тест: Завдання 1 — Book ===")

    print("\n-- Автоматичні тести --")

    b = Book("1984", "George Orwell", 328)
    assert b.title == "1984" and b.author == "George Orwell" and b.pages == 328
    print("[OK] Коректне створення об'єкта")

    b.print_info()

    assert Book("Short", "Author", 100).is_long_book() is False
    assert Book("Long",  "Author", 500).is_long_book() is True
    print("[OK] is_long_book()")

    b.title  = "Animal Farm"
    b.author = "Orwell"
    b.pages  = 112
    assert b.title == "Animal Farm" and b.author == "Orwell" and b.pages == 112
    print("[OK] Сеттери")

    for args, label in [
        (("",      "Author", 100), "порожній title"),
        (("Title", "",       100), "порожній author"),
        (("Title", "Author", -1 ), "від'ємні сторінки"),
        (("Title", "Author",  0 ), "0 сторінок"),
    ]:
        try:
            Book(*args)
            print(f"[FAIL] Не кинув ValueError: {label}")
        except ValueError:
            print(f"[OK] ValueError при: {label}")

    print("\n-- Інтерактивні тести --")
    while True:
        try:
            title  = input("  Назва книги : ").strip()
            author = input("  Автор       : ").strip()
            pages  = int(input("  Сторінок    : ").strip())
            b = Book(title, author, pages)
            b.print_info()
            print(f"  Довга книга : {b.is_long_book()}")
        except ValueError as e:
            print(f"  [Помилка] {e}")
        if input("Продовжити? (т/н): ").strip().lower() in ("н", "n"):
            break


# ─── ЗАВДАННЯ 2: CacheDecorator ───────────────────────────────────────────────

def test_task2_cache_decorator():
    print("\n=== Тест: Завдання 2 — CacheDecorator ===")

    print("\n-- Автоматичні тести --")

    class Calculator:
        call_count = 0

        @CacheDecorator
        def square(self, x):
            Calculator.call_count += 1
            return x * x

    calc = Calculator()

    assert calc.square(5) == 25 and Calculator.call_count == 1
    print("[OK] Перший виклик обчислює результат")

    assert calc.square(5) == 25 and Calculator.call_count == 1
    print("[OK] Повторний виклик повертає результат з кешу")

    assert calc.square(10) == 100 and Calculator.call_count == 2
    print("[OK] Новий аргумент обчислюється заново")

    calc2 = Calculator()
    assert calc2.square(5) == 25 and Calculator.call_count == 3
    print("[OK] Інший екземпляр має власний кеш (обчислює заново)")

    print("\n-- Інтерактивні тести --")

    class UserCalc:
        @CacheDecorator
        def power(self, base, exp):
            print("  [обчислення...]")
            return base ** exp

    uc = UserCalc()
    while True:
        try:
            base   = int(input("  Основа  : ").strip())
            exp    = int(input("  Степінь : ").strip())
            result = uc.power(base, exp)
            print(f"  Результат: {result}")
        except ValueError as e:
            print(f"  [Помилка] {e}")
        if input("Продовжити? (т/н): ").strip().lower() in ("н", "n"):
            break


# ─── ЗАВДАННЯ 3: Book & Library ───────────────────────────────────────────────

def test_task3_library():
    print("\n=== Тест: Завдання 3 — Book & Library ===")

    print("\n-- Автоматичні тести --")

    lib = Library()
    b1  = LibBook("Кобзар", "Тарас Шевченко", 312)
    b2  = LibBook("Тіні забутих предків", "Михайло Коцюбинський", 128)
    b3  = LibBook("Місто", "Валер'ян Підмогильний", 256)

    lib += b1
    lib += b2
    lib += b3
    assert len(lib) == 3
    print("[OK] Додавання книг через +=")

    lib -= b2.id
    assert len(lib) == 2
    print("[OK] Видалення книги через -= (за ID)")

    found = lib.find_by_title("Кобзар")
    assert found is not None and found.title == "Кобзар"
    print("[OK] Пошук за назвою")

    assert lib.find_by_title("Не існує") is None
    print("[OK] Пошук неіснуючої книги повертає None")

    for args, label in [
        (("",      "Author",  100), "порожній title"),
        (("Title", "",        100), "порожній author"),
        (("Title", "Author",  -5 ), "від'ємні сторінки"),
    ]:
        try:
            LibBook(*args)
            print(f"[FAIL] Не кинув ValueError: {label}")
        except ValueError:
            print(f"[OK] ValueError при: {label}")

    print("\n-- Інтерактивні тести --")
    lib2 = Library()
    while True:
        print("  1 — Додати книгу | 2 — Видалити за ID | 3 — Знайти за назвою | 4 — Показати всі")
        try:
            choice = input("  Вибір: ").strip()
            if choice == "1":
                title  = input("  Назва   : ").strip()
                author = input("  Автор   : ").strip()
                pages  = int(input("  Сторінок: ").strip())
                book = LibBook(title, author, pages)
                lib2 += book
                print(f"  Книгу додано (ID: {book.id})")
            elif choice == "2":
                bid = int(input("  ID книги: ").strip())
                lib2 -= bid
                print("  Видалено (якщо існувало)")
            elif choice == "3":
                title  = input("  Назва для пошуку: ").strip()
                result = lib2.find_by_title(title)
                result.print_info() if result else print("  Книгу не знайдено")
            elif choice == "4":
                lib2.print_all()
        except (ValueError, TypeError) as e:
            print(f"  [Помилка] {e}")
        if input("Продовжити? (т/н): ").strip().lower() in ("н", "n"):
            break


# ─── ЗАВДАННЯ 4: Student & StudentDatabase ────────────────────────────────────

def test_task4_student_database():
    print("\n=== Тест: Завдання 4 — Student & StudentDatabase ===")

    print("\n-- Автоматичні тести --")

    TEST_FILE = "test_students_auto.json"
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)
    db = StudentDatabase(TEST_FILE)

    s1 = Student("Іван",  20, [90, 85, 92])
    s2 = Student("Марія", 22, [78, 88, 95])

    assert round(s1.average_grade(), 2) == 89.0
    print("[OK] Середня оцінка")

    db.add_student(s1)
    db.add_student(s2)
    students = db.read_students()
    assert len(students) == 2
    print("[OK] Запис і читання студентів")

    found = db.find_student("Марія")
    assert found is not None and found.name == "Марія"
    print("[OK] Пошук студента за іменем")

    assert db.find_student("Невідомий") is None
    print("[OK] Пошук відсутнього студента повертає None")

    for args, label in [
        (("",      20, [90]),  "порожнє ім'я"),
        (("Іван",  -1, [90]),  "від'ємний вік"),
        (("Іван",  20, []  ),  "порожній список оцінок"),
    ]:
        try:
            Student(*args)
            print(f"[FAIL] Не кинув ValueError: {label}")
        except ValueError:
            print(f"[OK] ValueError при: {label}")

    os.remove(TEST_FILE)

    print("\n-- Інтерактивні тести --")
    INTER_FILE = "students_interactive.json"
    db2 = StudentDatabase(INTER_FILE)
    while True:
        print("  1 — Додати студента | 2 — Знайти студента | 3 — Показати всіх")
        try:
            choice = input("  Вибір: ").strip()
            if choice == "1":
                name   = input("  Ім'я              : ").strip()
                age    = int(input("  Вік               : ").strip())
                grades = [float(g.strip()) for g in input("  Оцінки (через кому): ").strip().split(",")]
                s = Student(name, age, grades)
                db2.add_student(s)
                print(f"  Додано. Середня: {s.average_grade():.2f}")
            elif choice == "2":
                name   = input("  Ім'я для пошуку: ").strip()
                result = db2.find_student(name)
                result.print_info() if result else print("  Студента не знайдено")
            elif choice == "3":
                all_students = db2.read_students()
                if not all_students:
                    print("  База порожня")
                else:
                    for s in all_students:
                        s.print_info()
        except ValueError as e:
            print(f"  [Помилка] {e}")
        if input("Продовжити? (т/н): ").strip().lower() in ("н", "n"):
            break


# ─── Запуск ───────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    test_task1_book()
    test_task2_cache_decorator()
    test_task3_library()
    test_task4_student_database()
