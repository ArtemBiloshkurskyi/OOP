import pytest

from media import Media, MediaQueue, Podcast, Song, Video


class Radio:
    """Об'єкт без спільного предка, але з потрібними методами."""

    def play(self):
        """Повертає рядок про відтворення."""
        return "Грає радіо"

    def duration(self):
        """Повертає тривалість."""
        return 60


def make_queue():
    queue = MediaQueue()
    queue.add(Song("А", 100))
    queue.add(Podcast("Б", 200))
    queue.add(Video("В", 300))
    return queue


def test_each_media_plays_in_its_own_way():
    assert Song("А", 10).play() == "Грає пісня: А"
    assert Podcast("Б", 10).play() == "Грає подкаст: Б"
    assert Video("В", 10).play() == "Грає відео: В"


def test_queue_total_duration_and_play_all():
    queue = make_queue()
    assert queue.total_duration() == 600
    assert queue.play_all() == [
        "Грає пісня: А", "Грає подкаст: Б", "Грає відео: В"]


def test_empty_queue_boundaries():
    queue = MediaQueue()
    assert queue.total_duration() == 0
    assert queue.play_all() == []
    assert Song("А", 0).duration() == 0


def test_queue_accepts_any_object_with_play_and_duration():
    queue = make_queue()
    queue.add(Radio())
    assert queue.total_duration() == 660
    assert queue.play_all()[-1] == "Грає радіо"


def test_all_media_share_one_interface():
    for media in (Song("А", 1), Podcast("Б", 1), Video("В", 1)):
        assert isinstance(media, Media)


@pytest.mark.parametrize("title, seconds", [("", 10), ("А", -1), ("А", 1.5),
                                            ("А", "10"), (None, 10)])
def test_invalid_media_raises_error(title, seconds):
    with pytest.raises(ValueError):
        Song(title, seconds)


@pytest.mark.parametrize("item", [None, 5, "text"])
def test_queue_rejects_objects_without_interface(item):
    with pytest.raises(ValueError):
        MediaQueue().add(item)


def test_base_media_cannot_play():
    with pytest.raises(NotImplementedError):
        Media("А", 1).play()
