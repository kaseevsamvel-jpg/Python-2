import random

class Unit:
    """Клас персонажа (бійця)."""
    def __init__(self, name, health=100, attack_power=10):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self, other_unit):
        """Атакує іншого юніта, зменшуючи його здоров'я."""
        # Додаємо невеликий розкид шкоди, щоб бій не був одноманітним
        damage = random.randint(self.attack_power - 3, self.attack_power + 5)
        other_unit.health -= damage
        
        # Здоров'я не може бути меншим за 0
        if other_unit.health < 0:
            other_unit.health = 0
            
        print(f"⚔️ {self.name} атакує {other_unit.name} і завдає {damage} шкоди! "
              f"(У {other_unit.name} залишилося {other_unit.health} HP)")

    def is_alive(self):
        """Повертає True, якщо юніт живий, і False, якщо загинув."""
        return self.health > 0


class Game:
    """Клас, що керує покроковим боєм."""
    def __init__(self, player_name, enemy_name="Тіньовий Страж"):
        self.player = Unit(player_name, health=100, attack_power=12)
        self.enemy = Unit(enemy_name, health=100, attack_power=11)

    def start_battle(self):
        """Запускає покроковий бій до перемоги одного з юнітів."""
        print(f"\n🔥 Починається бій: {self.player.name} проти {self.enemy.name}! 🔥\n")
        round_num = 1

        while self.player.is_alive() and self.enemy.is_alive():
            print(f"--- Раунд {round_num} ---")
            input("Натисніть Enter, щоб завдати удару...")

            # 1. Хід гравця
            self.player.attack(self.enemy)

            # 2. Хід ворога (тільки якщо він вижив після удару гравця)
            if self.enemy.is_alive():
                self.enemy.attack(self.player)

            print()
            round_num += 1

        # Підбиття підсумків бою
        if self.player.is_alive():
            print(f"🏆 Перемога! {self.player.name} здолав ворога!")
        else:
            print(f"💀 Поразка... {self.enemy.name} виявився сильнішим.")


def main():
    hero_name = input("Введіть ім'я вашого героя: ")
    game = Game(hero_name)
    game.start_battle()

main()
