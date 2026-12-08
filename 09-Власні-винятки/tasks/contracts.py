from functools import wraps

HALVING = 2


class ContractError(Exception):
    """Порушення контракту; зберігає вид (requires/ensures) і опис."""

    def __init__(self, kind, message):
        """Запам'ятовує вид контракту та повідомлення."""
        super().__init__(f"Порушено {kind}: {message}")
        self.kind = kind
        self.message = message


def requires(pred, msg):
    """Передумова: pred(*args) має бути True ще до виклику функції."""
    def decorator(fn):
        """Обгортає функцію перевіркою передумови."""
        @wraps(fn)
        def wrapper(*args, **kwargs):
            """Перевіряє передумову й викликає функцію."""
            if not pred(*args, **kwargs):
                raise ContractError("requires", msg)
            return fn(*args, **kwargs)
        return wrapper
    return decorator


def ensures(pred, msg):
    """Постумова: pred(result, *args) має бути True після виклику."""
    def decorator(fn):
        """Обгортає функцію перевіркою постумови."""
        @wraps(fn)
        def wrapper(*args, **kwargs):
            """Викликає функцію й перевіряє результат."""
            result = fn(*args, **kwargs)
            if not pred(result, *args, **kwargs):
                raise ContractError("ensures", msg)
            return result
        return wrapper
    return decorator


@requires(lambda n: isinstance(n, int) and n >= 0, "n >= 0")
@ensures(lambda r, n: r * r <= n < (r + 1) * (r + 1), "r² <= n < (r+1)²")
def isqrt(n):
    """Повертає цілу частину квадратного кореня з n (бінарний пошук)."""
    low, high = 0, n
    while low < high:
        middle = (low + high + 1) // HALVING
        if middle * middle <= n:
            low = middle
        else:
            high = middle - 1
    return low


class Stack:
    """Стек, у якого pop() має контракт «стек не порожній»."""

    def __init__(self):
        """Створює порожній стек."""
        self._items = []

    def push(self, item):
        """Додає елемент на вершину."""
        self._items.append(item)

    def is_empty(self):
        """Повертає True, якщо стек порожній."""
        return not self._items

    @requires(lambda self: not self.is_empty(), "стек не порожній")
    def pop(self):
        """Забирає верхній елемент (контракт перевіряє декоратор)."""
        return self._items.pop()
