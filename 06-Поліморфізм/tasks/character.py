import random
from itertools import cycle

WARRIOR_DAMAGE = 10
ARCHER_DAMAGE = 8
MAGE_DAMAGE = 15
MAGE_WEAK_DAMAGE = 1
MANA_COST = 10
DEFAULT_MANA = 30
MISS_CHANCE = 0.3
MAX_ROUNDS = 1000


class Character:
    """Персонаж зі спільним методом attack()."""

    def __init__(self, name):
        """Створює персонажа; ім'я не може бути порожнім."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name = name.strip()

    def attack(self):
        """Повертає завдану шкоду; кожен клас рахує її по-своєму."""
        raise NotImplementedError("Нащадок має реалізувати attack()")


class Warrior(Character):
    """Воїн: завжди б'є з однаковою силою."""

    def attack(self):
        """Повертає шкоду воїна."""
        return WARRIOR_DAMAGE


class Mage(Character):
    """Маг: витрачає ману, без мани б'є слабо."""

    def __init__(self, name, mana=DEFAULT_MANA):
        """Створює мага з початковою маною."""
        super().__init__(name)
        if not isinstance(mana, int) or mana < 0:
            raise ValueError("Мана має бути цілим числом >= 0")
        self.mana = mana

    def attack(self):
        """Повертає шкоду мага й витрачає ману, якщо її вистачає."""
        if self.mana < MANA_COST:
            return MAGE_WEAK_DAMAGE
        self.mana -= MANA_COST
        return MAGE_DAMAGE


class Archer(Character):
    """Лучник: промах визначає передана функція-«кубик»."""

    def __init__(self, name, dice=random.random):
        """Створює лучника; dice() повертає число від 0 до 1."""
        super().__init__(name)
        if not callable(dice):
            raise ValueError("dice має бути функцією")
        self._dice = dice

    def attack(self):
        """Повертає 0 при промаху, інакше шкоду лучника."""
        if self._dice() < MISS_CHANCE:
            return 0
        return ARCHER_DAMAGE


def battle(team, hp, max_rounds=MAX_ROUNDS):
    """Повертає, скільки раундів команда нищить ворога з hp здоров'я."""
    if not team:
        raise ValueError("Команда порожня")
    if not isinstance(hp, (int, float)) or hp <= 0:
        raise ValueError("hp має бути додатним числом")
    rounds = 0
    while hp > 0:
        if rounds >= max_rounds:
            raise RuntimeError("Команда не здолала ворога за ліміт раундів")
        hp -= sum(member.attack() for member in team)
        rounds += 1
    return rounds


def demo():
    """Показує бій команди з персонажів різних класів."""
    rolls = cycle((0.9, 0.1))
    team = [Warrior("Конан"), Mage("Мерлін"),
            Archer("Робін", lambda: next(rolls))]
    print("Раундів до перемоги:", battle(team, 100))


if __name__ == "__main__":
    demo()
