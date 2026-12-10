import pytest

from order_flow import Order
from order_states import InvalidTransition, OrderState, Paid


def test_full_happy_path():
    order = Order()
    assert order.status == "New"
    order.pay()
    assert order.status == "Paid"
    order.ship()
    assert order.status == "Shipped"
    order.deliver()
    assert order.status == "Delivered"


@pytest.mark.parametrize("steps", [[], ["pay"]])
def test_cancel_allowed_from_new_and_paid(steps):
    order = Order()
    for step in steps:
        getattr(order, step)()
    order.cancel()
    assert order.status == "Cancelled"


@pytest.mark.parametrize("steps", [["pay", "ship"],
                                   ["pay", "ship", "deliver"]])
def test_cancel_forbidden_later(steps):
    order = Order()
    for step in steps:
        getattr(order, step)()
    with pytest.raises(InvalidTransition):
        order.cancel()


@pytest.mark.parametrize("action", ["ship", "deliver"])
def test_cannot_skip_states(action):
    order = Order()
    with pytest.raises(InvalidTransition):
        getattr(order, action)()
    assert order.status == "New"


def test_cannot_pay_twice():
    order = Order()
    order.pay()
    with pytest.raises(InvalidTransition):
        order.pay()
    assert order.status == "Paid"


@pytest.mark.parametrize("action", ["pay", "ship", "deliver", "cancel"])
def test_final_states_allow_nothing(action):
    delivered, cancelled = Order(), Order()
    for step in ("pay", "ship", "deliver"):
        getattr(delivered, step)()
    cancelled.cancel()
    for order in (delivered, cancelled):
        with pytest.raises(InvalidTransition):
            getattr(order, action)()


def test_new_state_without_changing_existing_code():
    class OnHold(OrderState):
        NAME = "OnHold"

        def pay(self):
            return Paid()

    order = Order(OnHold())
    assert order.status == "OnHold"
    order.pay()
    assert order.status == "Paid"
    with pytest.raises(InvalidTransition):
        Order(OnHold()).ship()
