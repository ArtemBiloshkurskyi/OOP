class AppConfig:
    """Singleton: єдиний спільний об'єкт налаштувань програми.

    Стан зберігається в одному екземплярі свідомо: цього вимагає патерн.
    """

    _instance = None

    def __new__(cls):
        """Повертає той самий екземпляр при кожному виклику."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._values = {}
        return cls._instance

    def set(self, key, value):
        """Зберігає значення за ключем."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Ключ має бути непорожнім рядком")
        self._values[key] = value

    def get(self, key, default=None):
        """Повертає значення або default, якщо ключа немає."""
        return self._values.get(key, default)

    def reset(self):
        """Очищає всі налаштування (для тестів)."""
        self._values.clear()
