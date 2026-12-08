import pytest

from filesystem import File, Folder, Node


def make_tree():
    root = Folder("root")
    docs = root.add_folder("docs")
    docs.add_file("a.txt", 10)
    docs.add_folder("empty")
    root.add_file("b.txt", 5)
    return root


def test_total_size_is_recursive():
    assert make_tree().total_size() == 15


def test_count_files_is_recursive():
    assert make_tree().count_files() == 2


def test_find_returns_full_path():
    tree = make_tree()
    assert tree.find("a.txt") == "root/docs/a.txt"
    assert tree.find("b.txt") == "root/b.txt"
    assert tree.find("docs") == "root/docs"
    assert tree.find("root") == "root"


def test_find_returns_none_when_missing():
    assert make_tree().find("nope.txt") is None
    assert Folder("пуста").find("a") is None


def test_empty_folder_and_empty_file_boundaries():
    folder = Folder("пуста")
    assert folder.total_size() == 0 and folder.count_files() == 0
    folder.add_file("empty.txt", 0)
    assert folder.total_size() == 0 and folder.count_files() == 1


def test_folder_creates_its_children_itself():
    folder = Folder("root")
    file = folder.add_file("a.txt", 1)
    sub = folder.add_folder("sub")
    assert isinstance(file, File) and isinstance(sub, Folder)
    assert isinstance(file, Node) and isinstance(sub, Node)


def test_children_are_not_exposed_for_direct_changes():
    public = [n for n in dir(Folder("a")) if not n.startswith("_")]
    assert public == ["add_file", "add_folder", "count_files", "find", "name",
                      "total_size"]
    assert not hasattr(Folder("a"), "append")


def test_duplicate_names_are_rejected():
    folder = Folder("root")
    folder.add_file("a.txt", 1)
    with pytest.raises(ValueError):
        folder.add_file("a.txt", 2)
    with pytest.raises(ValueError):
        folder.add_folder("a.txt")
    assert folder.count_files() == 1


@pytest.mark.parametrize("name", ["", "   ", "a/b", None, 5])
def test_invalid_names_raise_error(name):
    with pytest.raises(ValueError):
        Folder("root").add_file(name, 1)
    with pytest.raises(ValueError):
        Folder(name)


@pytest.mark.parametrize("size", [-1, 1.5, "10", None])
def test_invalid_size_raises_error(size):
    with pytest.raises(ValueError):
        File("a.txt", size)


def test_abstract_node_cannot_be_created():
    with pytest.raises(TypeError):
        Node("a")
