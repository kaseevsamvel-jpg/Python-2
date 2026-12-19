class CoffeeOrder:
    def __init__(self, customer_name, size, coffee_type):
        self.customer_name = customer_name
        self.size = size
        self.coffee_type = coffee_type

    def calculate_price(self):
        coffee_prices = {'Espresso': 3.00, 'Cappuccino': 4.50, 'Latte': 4.75}
        base_price = coffee_prices.get(self.coffee_type, 0)
        if self.size == 'S':
            return base_price
        elif self.size == 'M':
            return base_price + 0.50
        elif self.size == 'L':
            return base_price + 1.00

    def display_order(self):
        price = self.calculate_price()
        print(f"Замовлення для {self.customer_name}: {self.size} {self.coffee_type} - {price:.2f} грн.")

class CoffeeShop:
    def __init__(self, name):
        self.name = name
        self.orders = []

    def take_order(self, order):
        self.orders.append(order)

    def list_orders(self):
        for order in self.orders:
            order.display_order()

    def total_revenue(self):
        total = sum(order.calculate_price() for order in self.orders)
        print(f"Загальний дохід: {total:.2f} грн.")

coffee_shop = CoffeeShop("My Coffee Place")

order1 = CoffeeOrder("Олександр", "M", "Cappuccino")
order2 = CoffeeOrder("Марія", "L", "Latte")
order3 = CoffeeOrder("Іван", "S", "Espresso")

coffee_shop.take_order(order1)  
coffee_shop.take_order(order2)
coffee_shop.take_order(order3)

coffee_shop.list_orders()
coffee_shop.total_revenue()