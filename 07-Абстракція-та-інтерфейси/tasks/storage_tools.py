from storage import CountingStorage, MemoryStorage, Storage


def backup(src, dst):
    """Копіює всі ключі з src у dst і повертає їх кількість."""
    if not isinstance(src, Storage) or not isinstance(dst, Storage):
        raise TypeError("Очікуються об'єкти Storage")
    keys = src.keys()
    for key in keys:
        dst.save(key, src.load(key))
    return len(keys)


def demo():
    """Показує backup між різними реалізаціями сховища."""
    source = CountingStorage(MemoryStorage())
    source.save("a", 1)
    source.save("b", 2)
    target = MemoryStorage()
    print("Скопійовано ключів:", backup(source, target))
    print("Ключі копії:", target.keys())
    print("Операцій у джерелі:", source.operations)
    try:
        Storage()
    except TypeError as error:
        print("Storage() заборонено:", error)


if __name__ == "__main__":
    demo()
