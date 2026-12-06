class Rectangle:
    """Клас для представлення прямокутника."""
    def __init__(self, width, height):
        """
        Конструктор класу Rectangle.
        :param width: Ширина прямокутника.
        :param height: Висота прямокутника.
        """
        self.width = width
        self.height = height

    def area(self):
        """Обчислює площу прямокутника."""
        return self.width * self.height

def main():
    """Основна функція для демонстрації."""
    # Створення об'єкта-прямокутника
    rect1 = Rectangle(10, 20)
    
    # Виведення інформації
    print(f"Прямокутник з шириною {rect1.width} та висотою {rect1.height}")
    print(f"Площа прямокутника: {rect1.area()}")

main()