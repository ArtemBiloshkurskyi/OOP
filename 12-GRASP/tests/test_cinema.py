import pytest

from cinema import Session, Standard, Vip
from cinema_service import BookingController, BookingRepository


@pytest.fixture
def controller():
    return BookingController(Session(10, 100), BookingRepository())


def test_standard_booking(controller):
    answer = controller.book(3, Standard())
    assert answer == {"ok": True, "seat": 3, "price": 100}


def test_vip_booking(controller):
    answer = controller.book(1, Vip())
    assert answer["ok"] is True
    assert answer["price"] == 150


def test_taken_seat_is_error(controller):
    controller.book(3, Standard())
    answer = controller.book(3, Vip())
    assert answer["ok"] is False
    assert "error" in answer


@pytest.mark.parametrize("seat", [0, 11, -1, "1", None])
def test_nonexistent_seat_is_error(controller, seat):
    answer = controller.book(seat, Standard())
    assert answer["ok"] is False
    assert answer["error"]


def test_failed_booking_not_stored():
    repo = BookingRepository()
    controller = BookingController(Session(2, 50), repo)
    controller.book(5, Standard())
    controller.book(1, Standard())
    assert repo.count() == 1


@pytest.mark.parametrize("seats, price", [(0, 1), (-1, 1), (1.5, 1),
                                          (1, -1), (1, "5")])
def test_invalid_session(seats, price):
    with pytest.raises(ValueError):
        Session(seats, price)


def test_repository_rejects_other_objects():
    with pytest.raises(TypeError):
        BookingRepository().add("бронь")
