import random

class Pet(object):
    """Віртуальний вихованець"""
    def __init__(self, name):
        print(f"Народилося нове звірятко на ім'я {name}!")
        self.name = name
        # Випадкові початкові значення
        self._hunger = random.randint(0, 10)
        self._boredom = random.randint(0, 10)

    def _pass_time(self):
        self._hunger += 1
        self._boredom += 1

    @property
    def mood(self):
        unhappiness = self._hunger + self._boredom
        if unhappiness < 5:
            m = "прекрасне"
        elif 5 <= unhappiness <= 10:
            m = "непогане"
        elif 11 <= unhappiness <= 15:
            m = "погане"
        else:
            m = "жахливе"
        return m

    def talk(self):
        print(f"Мене звати {self.name}, і я почуваюся {self.mood}")
        self._pass_time()

    def eat(self, food=4):
        print(f"{self.name}: Дякую! Це було смачно.")
        self._hunger -= food
        if self._hunger < 0:
            self._hunger = 0
        self._pass_time()

    def play(self, fun=4):
        print(f"{self.name}: Ура! Давай грати ще!")
        self._boredom -= fun
        if self._boredom < 0:
            self._boredom = 0
        self._pass_time()

def main():
    """Основна функція програми 'Зооферма'"""
    farm = []
    
    try:
        num_pets = int(input("Скільки звіряток ви хочете на фермі? "))
    except ValueError:
        print("Неправильне число. Створюємо 2 звірятка.")
        num_pets = 2

    for i in range(num_pets):
        pet_name = input(f"Як назвати звірятко №{i+1}? ")
        farm.append(Pet(pet_name))

    choice = None
    while choice != "0":
        print \
        ("""
        Зооферма
    
        0 - Вийти
        1 - Дізнатися про самопочуття всіх
        2 - Погодувати всіх
        3 - Пограти з усіма
        """)
    
        choice = input("Ваш вибір: ")
        print()

        if choice == "0":
            print("До побачення.")
        elif choice == "1":
            for pet in farm:
                pet.talk()
        elif choice == "2":
            for pet in farm:
                pet.eat()
        elif choice == "3":
            for pet in farm:
                pet.play()
        else:
            print("Вибачте, у меню немає такого пункту")

main()