class TV:
    """Клас, що імітує телевізор"""
    def __init__(self, brand, min_channel=1, max_channel=100, min_volume=0, max_volume=50):
        """Конструктор телевізора"""
        self.brand = brand
        self._channel = min_channel
        self._volume = (min_volume + max_volume) // 2
        self._MIN_CHANNEL = min_channel
        self._MAX_CHANNEL = max_channel
        self._MIN_VOLUME = min_volume
        self._MAX_VOLUME = max_volume

    def set_channel(self, number):
        """Встановлює номер каналу"""
        if self._MIN_CHANNEL <= number <= self._MAX_CHANNEL:
            self._channel = number
            print(f"Канал змінено на {self._channel}")
        else:
            print(f"Помилка: номер каналу має бути в діапазоні [{self._MIN_CHANNEL}, {self._MAX_CHANNEL}]")

    def increase_volume(self):
        """Збільшує гучність"""
        if self._volume < self._MAX_VOLUME:
            self._volume += 1
            print(f"Гучність: {self._volume}")
        else:
            print("Досягнуто максимальної гучності")

    def decrease_volume(self):
        """Зменшує гучність"""
        if self._volume > self._MIN_VOLUME:
            self._volume -= 1
            print(f"Гучність: {self._volume}")
        else:
            print("Досягнуто мінімальної гучності")

    def __str__(self):
        """Повертає поточний стан телевізора"""
        return f"Телевізор '{self.brand}': Канал - {self._channel}, Гучність - {self._volume}"

def main():
    """Основна функція для керування телевізором"""
    tv = TV("Samsung")

    choice = None
    while choice != "0":
        print("\n--- Меню керування TV ---")
        print(tv)
        print("1. Ввести номер каналу")
        print("2. Збільшити гучність")
        print("3. Зменшити гучність")
        print("0. Вимкнути телевізор")
        
        choice = input("Ваш вибір: ")

        if choice == "1":
            try:
                channel_num = int(input("Введіть номер каналу: "))
                tv.set_channel(channel_num)
            except ValueError:
                print("Будь ласка, введіть число.")
        elif choice == "2":
            tv.increase_volume()
        elif choice == "3":
            tv.decrease_volume()
        elif choice == "0":
            print("Телевізор вимкнено.")
        else:
            print("Невірна команда.")

main()