from abc import ABC, abstractmethod


class Plugin(ABC):
    """Абстрактний плагін: назва та перетворення даних."""

    @property
    @abstractmethod
    def name(self):
        """Повертає назву плагіна."""

    @abstractmethod
    def run(self, data):
        """Перетворює рядок data й повертає результат."""


class StripPlugin(Plugin):
    """Прибирає пробіли по краях."""

    @property
    def name(self):
        """Повертає назву плагіна."""
        return "strip"

    def run(self, data):
        """Повертає текст без пробілів по краях."""
        return data.strip()


class UpperPlugin(Plugin):
    """Робить літери великими."""

    @property
    def name(self):
        """Повертає назву плагіна."""
        return "upper"

    def run(self, data):
        """Повертає текст великими літерами."""
        return data.upper()


class ExclaimPlugin(Plugin):
    """Додає знак оклику."""

    @property
    def name(self):
        """Повертає назву плагіна."""
        return "exclaim"

    def run(self, data):
        """Повертає текст зі знаком оклику в кінці."""
        return f"{data}!"


class PluginManager:
    """Менеджер, що приймає лише підкласи Plugin."""

    def __init__(self):
        """Створює порожній менеджер."""
        self._plugins = []

    def register(self, cls):
        """Реєструє клас плагіна; чужі типи кидають TypeError."""
        if not (isinstance(cls, type) and issubclass(cls, Plugin)):
            raise TypeError("Очікується підклас Plugin")
        self._plugins.append(cls())

    def names(self):
        """Повертає назви плагінів у порядку реєстрації."""
        return [plugin.name for plugin in self._plugins]

    def run_all(self, data):
        """Застосовує плагіни по черзі до рядка data."""
        if not isinstance(data, str):
            raise ValueError("Дані мають бути рядком")
        for plugin in self._plugins:
            data = plugin.run(data)
        return data


def demo():
    """Показує ланцюжок різних плагінів і заборону Plugin()."""
    manager = PluginManager()
    for plugin_class in (StripPlugin, UpperPlugin, ExclaimPlugin):
        manager.register(plugin_class)
    print(manager.names(), manager.run_all("  привіт "))
    try:
        Plugin()
    except TypeError as error:
        print("Plugin() заборонено:", error)


if __name__ == "__main__":
    demo()
