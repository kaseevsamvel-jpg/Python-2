class Car:
    """Клас для представлення автомобіля."""
    def __init__(self, brand, model, year):
        """Конструктор автомобіля."""
        self.brand = brand
        self.model = model
        self.year = year
        self._speed = 0

    def accelerate(self):
        """Збільшує швидкість на 5 км/год."""
        self._speed += 5
        print(f"Швидкість збільшено. Поточна швидкість: {self._speed} км/год.")

    def brake(self):
        """Зменшує швидкість на 5 км/год."""
        self._speed -= 5
        if self._speed < 0:
            self._speed = 0
        print(f"Швидкість зменшено. Поточна швидкість: {self._speed} км/год.")

    def display_info(self):
        """Виводить інформацію про автомобіль."""
        print("\n--- Інформація про авто ---")
        print(f"Марка: {self.brand}")
        print(f"Модель: {self.model}")
        print(f"Рік випуску: {self.year}")
        print(f"Поточна швидкість: {self._speed} км/год.")

def main():
    """Основна функція."""
    my_car = Car("Tesla", "Model S", 2023)
    my_car.display_info()
    
    my_car.accelerate()
    my_car.accelerate()
    my_car.display_info()
    
    my_car.brake()
    my_car.brake()
    my_car.brake() # Швидкість стане 0, а не -5
    my_car.display_info()

main()