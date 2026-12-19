class Human:
    default_name = "Unknown"
    default_age = 0

    def __init__(self, name=default_name, age=default_age):
        self.name = name
        self.age = age
        self._money = 0
        self._house = None

    def info(self):
        return f"Имя: {self.name}, Возраст: {self.age}, Дом: {self._house}, Деньги: {self._money}"

    @staticmethod
    def default_info():
        return f"Имя по умолчанию: {self.default_name}, Возраст по умолчанию: {self.default_age}"

    def __make_deal(self, other):
        if self._money >= other.price:
            self._money -= other.price
            self._house = other
            return f"{self.name} купил дом по адресу {other.address} за {other.price} гривен."
        else:
            return f"{self.name} не хватает денег для покупки дома по адресу {other.address}."

    def earn_money(self, amount):
        self._money += amount
        return f"{self.name} заработал {amount} гривен. Всего денег: {self._money} гривен."

    def buy_house(self, price):
        house = House("ул. Пушкина, д. 10", price)
        return self.__make_deal(house)

class House:
    def __init__(self, area, price):
        self._area = area
        self._price = price

    def final_price(self):
        return self.price

class SmallHouse(House):
    def __init__(self, address, price, size):
        super().__init__(address, price)
        self.size = size