class Student:
    """Клас для представлення студента."""
    def __init__(self, name, grades):
        """
        Конструктор класу Student.
        :param name: Ім'я студента.
        :param grades: Список оцінок студента.
        """
        self.name = name
        self.grades = grades

    def average_grade(self):
        """Обчислює середній бал студента."""
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

def main():
    """Основна функція."""
    # Створення об'єкта-студента
    student1 = Student("Олена", [12, 10, 11, 9, 10])
    
    # Виведення середнього балу
    avg = student1.average_grade()
    print(f"Студент: {student1.name}")
    print(f"Оцінки: {student1.grades}")
    print(f"Середній бал: {avg:.2f}")

main()