from html import escape

HEADING = "heading"
PARAGRAPH = "paragraph"
LIST = "list"


class Document:
    """Документ, що виводить однакові елементи у різних форматах."""

    def render(self, elements):
        """Перетворює елементи (тип, вміст) на текст у цьому форматі."""
        if not isinstance(elements, (list, tuple)):
            raise ValueError("Елементи мають бути списком")
        renderers = {HEADING: self.heading, PARAGRAPH: self.paragraph,
                     LIST: self.bullet_list}
        lines = []
        for kind, content in elements:
            if kind not in renderers:
                raise ValueError(f"Невідомий тип елемента: {kind}")
            lines.append(renderers[kind](content))
        return "\n".join(lines)

    def heading(self, text):
        """Виводить заголовок."""
        raise NotImplementedError("Формат має реалізувати heading()")

    def paragraph(self, text):
        """Виводить абзац."""
        raise NotImplementedError("Формат має реалізувати paragraph()")

    def bullet_list(self, items):
        """Виводить список."""
        raise NotImplementedError("Формат має реалізувати bullet_list()")


class PlainText(Document):
    """Звичайний текст."""

    def heading(self, text):
        """Заголовок великими літерами."""
        return text.upper()

    def paragraph(self, text):
        """Абзац без розмітки."""
        return text

    def bullet_list(self, items):
        """Список із зірочками."""
        return "\n".join(f"* {item}" for item in items)


class Markdown(Document):
    """Розмітка Markdown."""

    def heading(self, text):
        """Заголовок першого рівня."""
        return f"# {text}"

    def paragraph(self, text):
        """Абзац без розмітки."""
        return text

    def bullet_list(self, items):
        """Список із дефісами."""
        return "\n".join(f"- {item}" for item in items)


class Html(Document):
    """Розмітка HTML із екрануванням спецсимволів."""

    def heading(self, text):
        """Заголовок h1."""
        return f"<h1>{escape(text)}</h1>"

    def paragraph(self, text):
        """Абзац p."""
        return f"<p>{escape(text)}</p>"

    def bullet_list(self, items):
        """Маркований список ul."""
        body = "".join(f"<li>{escape(str(item))}</li>" for item in items)
        return f"<ul>{body}</ul>"


def demo():
    """Показує один набір елементів у різних форматах."""
    elements = [(HEADING, "Новини"), (PARAGRAPH, "Сьогодні тепло."),
                (LIST, ["дощ", "вітер"])]
    for document in (PlainText(), Markdown(), Html()):
        print(f"--- {document.__class__.__name__} ---")
        print(document.render(elements))


if __name__ == "__main__":
    demo()
