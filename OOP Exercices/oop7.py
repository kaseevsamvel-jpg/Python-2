class Tomato:
    states = ['green', 'yellow', 'red']
    
    def __init__(self, index):
        self._index = index
        self._state = self.states[0]

    def grow(self):
        current_index = self.states.index(self._state)
        if current_index < len(self.states) - 1:
            self._state = self.states[current_index + 1]

    def is_ripe(self):
        return self._state == 'red'

class TomatoBush:
    
    def __init__(self, num_tomatoes):
        self.tomatoes = [Tomato(index) for index in range(num_tomatoes)]

    def grow_all(self):
        for tomato in self.tomatoes:
            tomato.grow()

    def all_are_ripe(self):
        return all(tomato.is_ripe() for tomato in self.tomatoes)

    def give_away_all(self):
        self.tomatoes.clear()

class Gardener:
    
    def __init__(self, name, plant):
        self.name = name
        self._plant = plant

    def work(self):
        print(f"{self.name} працює на городі.")
        self._plant.grow_all()

    def harvest(self):
        if self._plant.all_are_ripe():
            print(f"{self.name} збирає урожай.")
            self._plant.give_away_all()
        else:
            print("Помідори ще не дозріли.")

    @staticmethod
    def knowledge_base():
        print("Помідори проходять три стадії дозрівання: зелений, жовтий, червоний. "
              "Щоб зібрати урожай, всі помідори повинні бути червоними.")
        
Gardener.knowledge_base()

TomatoBush1 = TomatoBush(5)
Gardener1 = Gardener("Олександр", TomatoBush1)

Gardener1.harvest()

while not TomatoBush1.all_are_ripe():  # Спроба зібрати урожай до дозрівання
    Gardener1.work()  # Робота на городі для дозрівання помідорів   

Gardener1.harvest()  # Збір урожаю після дозрівання