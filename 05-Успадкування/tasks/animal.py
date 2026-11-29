NO_SOUND = "..."


class Animal:
    """Тварина з іменем; кожен вид має власний звук."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name = name.strip()

    def speak(self):
        """Повертає звук тварини (базова тварина мовчить)."""
        return NO_SOUND

    def intro(self):
        """Представляє тварину, використовуючи speak() нащадка."""
        return f"{self.name} каже: {self.speak()}"


class Dog(Animal):
    """Собака: гавкає."""

    def speak(self):
        """Повертає гавкіт."""
        return "Гав!"


class Cat(Animal):
    """Кіт: нявкає."""

    def speak(self):
        """Повертає нявкання."""
        return "Няв!"


class Cow(Animal):
    """Корова: мукає."""

    def speak(self):
        """Повертає мукання."""
        return "Му!"
