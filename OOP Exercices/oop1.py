class Soda:

    def __init__(self, ingredient):
        if isinstance(ingredient, str):
            self.ingredient = ingredient
        else:
            self.ingredient = None

    def show_my_drink(self):
        if self.ingredient:
            print(f'Газована вода та {self.ingredient}.')
        else:
            print('Звичайна газована вода.')

# main
drink1 = Soda("лимон")
drink2 = Soda("малина")
drink3 = Soda(None)

drink1.show_my_drink()
drink2.show_my_drink()
drink3.show_my_drink()