import re

class Taggable:
    def tag(self):
        raise NotImplementedError("Метод tag() должен быть переопределен!")

class Book(Taggable):
    def __init__(self, author, title):
        if not title or title.strip() == "":
            raise ValueError("Название книги не может быть пустым!")
        self.author = author
        self.title = title
        self.code = None  # Код присваивается автоматически при добавлении в библиотеку

    def tag(self):
        # Разбиваем строку на слова, игнорируя знаки препинания
        words = re.findall(r'\b\w+\b', self.title)
        # Возвращаем только те, что начинаются с большой буквы
        return [word for word in words if word[0].isupper()]

    def __str__(self):
        # Форматируем имя автора: "Leo Tolstoi" -> "L.Tolstoi"
        parts = self.author.split()
        if len(parts) >= 2:
            short_author = f"{parts[0][0]}.{parts[1]}"
        else:
            short_author = self.author
        return f"[{self.code}] {short_author} '{self.title}'"

class Library:
    # Статический член класса для генерации уникальных кодов книг
    _current_book_code = 1

    def __init__(self, number, address):
        self.number = number
        self.address = address
        self.books = []

    def __iadd__(self, other):
        """Перегрузка оператора += для добавления книги"""
        if isinstance(other, Book):
            other.code = Library._current_book_code
            Library._current_book_code += 1
            self.books.append(other)
            return self
        raise TypeError("Можно добавлять только объекты класса Book")

    def __iter__(self):
        """Сделай объект итерируемым для цикла for ... in lib"""
        return iter(self.books)


# --- Проверка работы ---
if __name__ == "__main__":
    lib = Library(1, '51 Some str., NY')
    lib += Book('Leo Tolstoi', 'War and Peace')
    lib += Book('Charles Dickens', 'David Copperfield')

    for book in lib:
        print(book)
        print(book.tag())
