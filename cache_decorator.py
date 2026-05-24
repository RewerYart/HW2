# 2. Напишіть клас-декоратор, який кешує результати методів класу, використовуючи аргументи методу як ключ для кешу. 
#  Якщо метод викликається з тими ж аргументами, повертайте вже обчислений результат з кешу. Якщо ні - обчислюйте 
#  і зберігайте результат у кеш.

class CacheDecorator:
    def __init__(self, func):
        self.func = func
        self.cache = {}

    def __get__(self, instance, owner):
        def wrapper(*args, **kwargs):
            key = (instance, args, tuple(sorted(kwargs.items())))

            if key in self.cache:
                print("Returning cached result")
                return self.cache[key]

            result = self.func(instance, *args, **kwargs)
            self.cache[key] = result
            return result

        return wrapper