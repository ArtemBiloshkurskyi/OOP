class Duck:
    """Качка; не має спільного предка з іншими класами."""

    def quote(self):
        """Повертає цитату качки."""
        return "Кря!"


class Robot:
    """Робот із моделлю; не має спільного предка з іншими класами."""

    def __init__(self, model):
        """Створює робота; модель не може бути порожньою."""
        if not isinstance(model, str) or not model.strip():
            raise ValueError("Модель не може бути порожньою")
        self.model = model.strip()

    def quote(self):
        """Повертає цитату робота."""
        return f"{self.model}: бззз"


class Person:
    """Людина з улюбленою фразою; без спільного предка."""

    def __init__(self, name, phrase):
        """Створює людину; ім'я та фраза не можуть бути порожніми."""
        if not name or not phrase:
            raise ValueError("Ім'я та фраза не можуть бути порожніми")
        self.name = name
        self.phrase = phrase

    def quote(self):
        """Повертає цитату людини."""
        return self.phrase


def chorus(objs):
    """Збирає цитати; об'єкти без методу quote() пропускаються."""
    quotes = []
    for obj in objs:
        quote = getattr(obj, "quote", None)
        if callable(quote):
            quotes.append(quote())
    return quotes


def demo():
    """Показує хор із різнорідних об'єктів, один із яких мовчить."""
    objs = [Duck(), Robot("RX-78"), Person("Іван", "Привіт!"), 42]
    print(chorus(objs))


if __name__ == "__main__":
    demo()
