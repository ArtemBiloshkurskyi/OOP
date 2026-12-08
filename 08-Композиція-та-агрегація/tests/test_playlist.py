import pytest

from playlist import Playlist, Song


def make_playlist():
    return Playlist([Song("Ой у лузі"), Song("Щедрик")])


def test_shallow_copy_shares_songs():
    original = make_playlist()
    copy = original.shallow_copy()
    copy.songs()[0].title = "Нова назва"
    assert original.songs()[0].title == "Нова назва"
    assert copy.songs()[0] is original.songs()[0]


def test_deep_copy_does_not_share_songs():
    original = make_playlist()
    copy = original.deep_copy()
    copy.songs()[0].title = "Нова назва"
    assert original.songs()[0].title == "Ой у лузі"
    assert copy.songs()[0] is not original.songs()[0]


def test_shallow_copy_has_its_own_list():
    original = make_playlist()
    copy = original.shallow_copy()
    copy.add(Song("Ще одна"))
    assert len(copy) == 3
    assert len(original) == 2


def test_copies_of_empty_playlist():
    empty = Playlist()
    assert len(empty.shallow_copy()) == 0
    assert len(empty.deep_copy()) == 0


def test_songs_returns_read_only_tuple():
    playlist = make_playlist()
    assert isinstance(playlist.songs(), tuple)
    with pytest.raises(TypeError):
        playlist.songs()[0] = Song("Інша")


def test_song_can_exist_without_playlist():
    song = Song("  Щедрик ")
    assert song.title == "Щедрик"
    assert len(Playlist([song])) == 1


@pytest.mark.parametrize("title", ["", "   ", None, 5])
def test_invalid_song_title_raises_error(title):
    with pytest.raises(ValueError):
        Song(title)
    song = Song("Назва")
    with pytest.raises(ValueError):
        song.title = title
    assert song.title == "Назва"


def test_playlist_accepts_only_songs():
    with pytest.raises(TypeError):
        Playlist(["не пісня"])
    with pytest.raises(TypeError):
        Playlist().add("не пісня")
    with pytest.raises(ValueError):
        Playlist("абв")
