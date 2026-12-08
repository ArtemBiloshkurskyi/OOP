class _Node:
    """Вузол бінарного дерева пошуку."""

    def __init__(self, value):
        """Створює вузол без нащадків."""
        self.value = value
        self.left = None
        self.right = None


class BST:
    """Бінарне дерево пошуку; дублікати ігноруються."""

    def __init__(self):
        """Створює порожнє дерево."""
        self._root = None
        self._size = 0

    def insert(self, value):
        """Додає значення; наявне значення не дублюється."""
        if self._root is None:
            self._root = _Node(value)
            self._size += 1
            return
        node = self._root
        while value != node.value:
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, _Node(value))
                self._size += 1
                return
            node = child

    def __contains__(self, value):
        """Шукає значення спуском по дереву."""
        node = self._root
        while node is not None and node.value != value:
            node = node.left if value < node.value else node.right
        return node is not None

    def __len__(self):
        """Повертає кількість значень."""
        return self._size

    def __iter__(self):
        """Генератор обходу «зліва-направо» (від меншого до більшого)."""
        yield from self._walk(self._root)

    def height(self):
        """Повертає висоту дерева (порожнє має 0)."""
        return self._height(self._root)

    def min(self):
        """Повертає найменше значення."""
        return self._edge("left")

    def max(self):
        """Повертає найбільше значення."""
        return self._edge("right")

    def _edge(self, side):
        """Іде до краю дерева в бік side і повертає значення."""
        if self._root is None:
            raise ValueError("Дерево порожнє")
        node = self._root
        while getattr(node, side) is not None:
            node = getattr(node, side)
        return node.value

    @staticmethod
    def _walk(node):
        """Рекурсивно віддає значення через yield from."""
        if node is not None:
            yield from BST._walk(node.left)
            yield node.value
            yield from BST._walk(node.right)

    @staticmethod
    def _height(node):
        """Рекурсивно рахує висоту піддерева."""
        if node is None:
            return 0
        return 1 + max(BST._height(node.left), BST._height(node.right))
