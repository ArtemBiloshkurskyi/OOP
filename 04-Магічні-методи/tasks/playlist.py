class Playlist:
    """Плейліст: підтримує len, індекси, зрізи, in, for, bool, + та +=."""

    def __init__(self, songs=()):
        if not isinstance(songs, (list, tuple)):
            raise ValueError("Пісні мають бути списком або кортежем")
        self._songs = [self._validated(song) for song in songs]

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        result = self._songs[index]
        if isinstance(index, slice):
            return Playlist(result)
        return result

    def __contains__(self, song):
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)

    def __bool__(self):
        return len(self._songs) > 0

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        return Playlist(self._songs + other._songs)

    def __iadd__(self, song):
        if not isinstance(song, str):
            return NotImplemented
        self._songs.append(self._validated(song))
        return self

    def __repr__(self):
        return f"Playlist({self._songs!r})"

    def __str__(self):
        return ", ".join(self._songs)

    @staticmethod
    def _validated(song):
        """Повертає назву пісні або кидає ValueError, якщо вона порожня."""
        if not isinstance(song, str) or not song:
            raise ValueError("Назва пісні має бути непорожнім рядком")
        return song
