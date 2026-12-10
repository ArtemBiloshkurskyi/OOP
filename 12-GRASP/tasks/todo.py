class TodoList:
    """GRASP Information Expert: список знає свої записи, але не UI."""

    def __init__(self):
        """Створює порожній список."""
        self._items = []

    def add(self, text):
        """Додає завдання з непорожнім текстом."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Текст не може бути порожнім")
        self._items.append([text.strip(), False])

    def done(self, number):
        """Позначає завдання виконаним (номери з 1) і повертає його текст."""
        if not isinstance(number, int) or not 1 <= number <= len(self._items):
            raise ValueError("Немає завдання з таким номером")
        self._items[number - 1][1] = True
        return self._items[number - 1][0]

    def items(self):
        """Повертає кортеж пар (текст, виконано) лише для читання."""
        return tuple((text, done) for text, done in self._items)


class TodoController:
    """GRASP Controller: приймає команди від UI, керує моделлю, відповідає."""

    def __init__(self, todo):
        """Створює контролер для моделі списку завдань."""
        self._todo = todo

    def handle(self, command):
        """Виконує команду «add текст», «done N» або «list»."""
        verb, _, argument = command.strip().partition(" ")
        handlers = {"add": self._add, "done": self._done, "list": self._list}
        if verb not in handlers:
            return f"Невідома команда: {command.strip()!r}"
        try:
            return handlers[verb](argument.strip())
        except ValueError as error:
            return f"Помилка: {error}"

    def _add(self, argument):
        """Додає завдання й повертає відповідь."""
        self._todo.add(argument)
        return f"Додано: {argument}"

    def _done(self, argument):
        """Виконує завдання за номером і повертає відповідь."""
        if not argument.isdigit():
            raise ValueError("Потрібен номер завдання")
        return f"Виконано: {self._todo.done(int(argument))}"

    def _list(self, argument):
        """Повертає нумерований список (аргумент не використовується)."""
        lines = [f"{number}. [{'x' if done else ' '}] {text}"
                 for number, (text, done) in enumerate(self._todo.items(), 1)]
        return "\n".join(lines) or "Список порожній"


def run_ui(controller, lines, output=print):
    """Тонкий UI без логіки: передає рядки контролеру й виводить відповіді."""
    for line in lines:
        output(controller.handle(line))
