class BankAccount:
    """Клас для представлення банківського рахунку."""
    def __init__(self, initial_balance=0):
        """Конструктор рахунку."""
        if initial_balance >= 0:
            self._balance = initial_balance
        else:
            self._balance = 0
            print("Початковий баланс не може бути від'ємним. Встановлено 0.")

    def deposit(self, amount):
        """Внесення коштів на рахунок."""
        if amount > 0:
            self._balance += amount
            print(f"Рахунок поповнено на {amount}. Поточний баланс: {self._balance}")
        else:
            print("Сума поповнення має бути додатньою.")

    def withdraw(self, amount):
        """Зняття коштів з рахунку."""
        if amount <= 0:
            print("Сума для зняття має бути додатньою.")
        elif self._balance >= amount:
            self._balance -= amount
            print(f"Знято {amount}. Залишок на рахунку: {self._balance}")
        else:
            print(f"Недостатньо коштів. Баланс: {self._balance}, спроба зняти: {amount}")

    def get_balance(self):
        """Повертає поточний баланс."""
        return self._balance

def main():
    """Основна функція."""
    # Створення рахунку
    acc = BankAccount(1000)
    print(f"Початковий баланс: {acc.get_balance()}")

    # Демонстрація роботи
    acc.deposit(500)
    acc.withdraw(200)
    acc.withdraw(1500) # Спроба зняти більше, ніж є
    acc.deposit(-100) # Спроба поповнити на від'ємну суму
    
    print(f"Кінцевий баланс: {acc.get_balance()}")

main()