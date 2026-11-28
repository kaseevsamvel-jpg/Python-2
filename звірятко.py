# Моє звірятко

class Pet(object):
    """Віртуальне звірятко"""
    total = 0

    @staticmethod
    def status():
        print("Загальна кількість звірят", Pet.total)

    def __init__(self, name, hunger = 0, boredom = 0):
        self._name = name
        self.hunger = hunger
        self.boredom = boredom
        Pet.total += 1

    def _pass_time(self):
        self.hunger += 1
        self.boredom += 1
    @property
    def mood(self):
        unhappiness = self.hunger + self.boredom
        if unhappiness < 5:
            m = "прекрасно"
        elif 5 <= unhappiness <= 10:
            m = "непогано"
        elif 11 <= unhappiness <= 15:
            m = "не сказати щоб добре"
        else:
            m = "жахливо"
        return m
    
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, new_name):
        if new_name == "":
            print("Ім'я звірятка не може бути порожнім рядком.")
        else:
            self._name = new_name
            print("Ім'я звірятка змінено")
    
    def talk(self):
        print("Мене звати", self.name,
              ",і зараз я почуваюся", self.mood)
        self._pass_time()
    
    def eat(self, food = 4):
        print("Мррр... Дякую!")
        self.hunger -= food
        if self.hunger < 0:
            self.hunger = 0
        self._pass_time()
    
    def play(self, fun = 4):
        print("Уііі!")
        self.boredom -= fun
        if self.boredom < 0:
            self.boredom = 0
        self._pass_time()

def main():
    pet_name = input("Як би ви хотіли назвати своє звірятко? ")
    pet = Pet(pet_name)

    choice = None
    while choice != "0":
        print \
        ("""
        Моє звірятко:
            
            0 - Вийти
            1 - Почути, як почувається звірятко
            2 - Погодувати звірятко
            3 - Пограти зі звірятком
            """)
        choice = input("Ваш вибір: ")
        print()

        # вихід
        if choice == "0":
            print("До побачення.")

        # почути, як почувається звірятко
        elif choice == "1":
            pet.talk()

        # погодувати звірятко
        elif choice == "2":
            pet.eat()

        # пограти зі звірятком
        elif choice == "3":
            pet.play()

        # незрозуміле введення користувача
        else:
            print("Вибачте, у меню немає такого пункту", choice)

main()