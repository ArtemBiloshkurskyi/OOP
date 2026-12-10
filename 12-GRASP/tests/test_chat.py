import pytest

from chat import ChatRoom, ChatUser


@pytest.fixture
def room_with_users():
    room = ChatRoom()
    users = [ChatUser("Оля"), ChatUser("Іван"), ChatUser("Петро")]
    for user in users:
        room.join(user)
    return room, users


def test_broadcast_to_all_except_sender(room_with_users):
    _, (olya, ivan, petro) = room_with_users
    olya.say("Привіт")
    assert ivan.messages() == (("Оля", "Привіт"),)
    assert petro.messages() == (("Оля", "Привіт"),)
    assert olya.messages() == ()


def test_no_messages_after_leave(room_with_users):
    room, (olya, ivan, petro) = room_with_users
    room.leave(ivan)
    olya.say("Привіт")
    assert ivan.messages() == ()
    assert petro.messages() == (("Оля", "Привіт"),)


def test_say_outside_room_raises():
    with pytest.raises(RuntimeError):
        ChatUser("Оля").say("Привіт")


def test_say_after_leave_raises(room_with_users):
    room, (olya, _, _) = room_with_users
    room.leave(olya)
    with pytest.raises(RuntimeError):
        olya.say("Привіт")


def test_join_errors(room_with_users):
    room, (olya, _, _) = room_with_users
    with pytest.raises(ValueError):
        room.join(olya)
    with pytest.raises(TypeError):
        room.join("Оля")


def test_leave_unknown_user():
    with pytest.raises(ValueError):
        ChatRoom().leave(ChatUser("Оля"))


def test_empty_text_and_name(room_with_users):
    _, (olya, _, _) = room_with_users
    with pytest.raises(ValueError):
        olya.say("  ")
    with pytest.raises(ValueError):
        ChatUser("")
