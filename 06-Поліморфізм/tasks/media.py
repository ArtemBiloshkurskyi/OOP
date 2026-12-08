class Media:
    """Медіа з назвою та тривалістю в секундах."""

    def __init__(self, title, seconds):
        """Створює медіа; тривалість має бути цілим числом >= 0."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва не може бути порожньою")
        if not isinstance(seconds, int) or seconds < 0:
            raise ValueError("Тривалість має бути цілим числом >= 0")
        self.title = title.strip()
        self._seconds = seconds

    def duration(self):
        """Повертає тривалість у секундах."""
        return self._seconds

    def play(self):
        """Повертає рядок про відтворення; кожен вид робить це по-своєму."""
        raise NotImplementedError("Нащадок має реалізувати play()")


class Song(Media):
    """Пісня."""

    def play(self):
        """Повертає рядок про відтворення пісні."""
        return f"Грає пісня: {self.title}"


class Podcast(Media):
    """Подкаст."""

    def play(self):
        """Повертає рядок про відтворення подкасту."""
        return f"Грає подкаст: {self.title}"


class Video(Media):
    """Відео."""

    def play(self):
        """Повертає рядок про відтворення відео."""
        return f"Грає відео: {self.title}"


class MediaQueue:
    """Черга медіа різних видів зі спільним інтерфейсом."""

    def __init__(self):
        """Створює порожню чергу."""
        self._items = []

    def add(self, media):
        """Додає медіа; воно має мати методи play() і duration()."""
        if not all(callable(getattr(media, name, None))
                   for name in ("play", "duration")):
            raise ValueError("Очікується медіа з play() і duration()")
        self._items.append(media)

    def total_duration(self):
        """Повертає загальну тривалість черги в секундах."""
        return sum(item.duration() for item in self._items)

    def play_all(self):
        """Відтворює все по черзі й повертає список рядків."""
        return [item.play() for item in self._items]


def demo():
    """Показує чергу з медіа різних класів."""
    queue = MediaQueue()
    for media in (Song("Ой у лузі", 180), Podcast("Новини", 1200),
                  Video("Лекція", 3600)):
        queue.add(media)
    print(queue.play_all())
    print("Загальна тривалість, с:", queue.total_duration())


if __name__ == "__main__":
    demo()
