import copy


class Song:
    """Пісня існує незалежно від плейлиста (агрегація)."""

    def __init__(self, title):
        """Створює пісню; назва перевіряється сеттером."""
        self.title = title

    @property
    def title(self):
        """Повертає назву пісні."""
        return self._title

    @title.setter
    def title(self, value):
        """Змінює назву; вона не може бути порожньою."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Назва не може бути порожньою")
        self._title = value.strip()


class Playlist:
    """Агрегація: плейлист містить пісні, створені поза ним."""

    def __init__(self, songs=()):
        """Створює плейлист зі списку пісень."""
        if not isinstance(songs, (list, tuple)):
            raise ValueError("Пісні мають бути списком або кортежем")
        self._songs = []
        for song in songs:
            self.add(song)

    def __len__(self):
        """Повертає кількість пісень."""
        return len(self._songs)

    def add(self, song):
        """Додає пісню до плейлиста."""
        if not isinstance(song, Song):
            raise TypeError("Очікується об'єкт Song")
        self._songs.append(song)

    def songs(self):
        """Повертає кортеж пісень (лише для читання)."""
        return tuple(self._songs)

    def shallow_copy(self):
        """Повертає копію зі своїм списком, але з тими самими піснями."""
        return Playlist(self._songs)

    def deep_copy(self):
        """Повертає повністю незалежну копію разом із піснями."""
        return copy.deepcopy(self)
