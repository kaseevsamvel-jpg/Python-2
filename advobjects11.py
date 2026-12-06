class Book:
    """Клас для представлення окремої книги."""
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"«{self.title}» — {self.author} ({self.year} р.)"


class Library:
    """Клас для представлення бібліотеки, яка зберігає об'єкти книг."""
    def __init__(self, name):
        self.name = name
        self.books = []  # Початково бібліотека порожня

    def add_book(self, book):
        """Додає об'єкт Book до списку бібліотеки."""
        self.books.append(book)
        print(f"Книгу {book} додано до бібліотеки «{self.name}».")

    def find_book(self, title):
        """Шукає книгу за назвою (без урахування регістру літер)."""
        for book in self.books:
            if book.title.lower() == title.lower():
                print(f"Знайдено книгу: {book}")
                return book
        print(f"Книгу з назвою «{title}» не знайдено.")
        return None

    def display_books(self):
        """Виводить усі наявні книги в бібліотеці."""
        print(f"\n--- Каталог бібліотеки «{self.name}» ---")
        if not self.books:
            print("У бібліотеці поки що немає книг.")
        else:
            for index, book in enumerate(self.books, start=1):
                print(f"{index}. {book}")


def main():
    # 1. Створюємо бібліотеку
    my_lib = Library("Центральна міська бібліотека")

    # 2. Створюємо об'єкти книг
    b1 = Book("Кобзар", "Тарас Шевченко", 1840)
    b2 = Book("Тіні забутих предків", "Михайло Коцюбинський", 1911)
    b3 = Book("1984", "Джордж Орвелл", 1949)

    # 3. Додаємо книги до бібліотеки
    my_lib.add_book(b1)
    my_lib.add_book(b2)
    my_lib.add_book(b3)

    # 4. Переглядаємо всі книги
    my_lib.display_books()

    # 5. Шукаємо книги (існуючу та неіснуючу)
    print("\n--- Пошук книг ---")
    my_lib.find_book("кобзар")
    my_lib.find_book("Гаррі Поттер")

main()
