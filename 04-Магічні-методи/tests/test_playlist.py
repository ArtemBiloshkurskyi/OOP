import pytest

from playlist import Playlist


def make_playlist():
    return Playlist(["a", "b", "c"])


def test_len_index_and_negative_index():
    playlist = make_playlist()
    assert len(playlist) == 3
    assert playlist[0] == "a"
    assert playlist[-1] == "c"


def test_slice_returns_playlist():
    part = make_playlist()[1:]
    assert isinstance(part, Playlist)
    assert list(part) == ["b", "c"]


def test_in_for_and_bool():
    playlist = make_playlist()
    assert "b" in playlist
    assert "z" not in playlist
    assert [song for song in playlist] == ["a", "b", "c"]
    assert playlist
    assert not Playlist()


def test_add_returns_new_playlist():
    first, second = make_playlist(), Playlist(["d"])
    merged = first + second
    assert list(merged) == ["a", "b", "c", "d"]
    assert len(first) == 3 and len(second) == 1


def test_iadd_adds_song_in_place():
    playlist = make_playlist()
    same_object = playlist
    playlist += "d"
    assert playlist is same_object
    assert list(playlist) == ["a", "b", "c", "d"]


def test_iadd_with_playlist_merges_into_new_object():
    playlist = Playlist(["a"])
    original = playlist
    playlist += Playlist(["b"])
    assert list(playlist) == ["a", "b"]
    assert list(original) == ["a"]


def test_str_and_repr():
    assert str(make_playlist()) == "a, b, c"
    assert repr(Playlist(["a"])) == "Playlist(['a'])"


@pytest.mark.parametrize("songs", ["abc", 5, None, ["a", ""], ["a", 1]])
def test_invalid_songs_raise_error(songs):
    with pytest.raises(ValueError):
        Playlist(songs)


def test_invalid_added_song_raises_error():
    playlist = make_playlist()
    with pytest.raises(ValueError):
        playlist += ""
    with pytest.raises(TypeError):
        playlist += 5
    assert len(playlist) == 3


def test_incompatible_types_give_not_implemented():
    playlist = make_playlist()
    assert playlist.__add__("x") is NotImplemented
    assert playlist.__iadd__(5) is NotImplemented
    with pytest.raises(TypeError):
        playlist + "x"
    with pytest.raises(IndexError):
        playlist[10]
