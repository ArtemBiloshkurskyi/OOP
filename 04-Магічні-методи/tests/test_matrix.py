import pytest

from matrix import Matrix


def make_matrix():
    return Matrix([[1, 2], [3, 4]])


def test_getitem_with_tuple_index():
    matrix = make_matrix()
    assert matrix[0, 1] == 2
    assert matrix[1, 0] == 3
    assert matrix.shape == (2, 2)


def test_add_returns_new_matrix():
    first, second = make_matrix(), Matrix([[10, 20], [30, 40]])
    total = first + second
    assert total == Matrix([[11, 22], [33, 44]])
    assert total is not first
    assert first == make_matrix()


def test_multiplication_by_number_from_both_sides():
    matrix = make_matrix()
    assert matrix * 2 == Matrix([[2, 4], [6, 8]])
    assert 2 * matrix == Matrix([[2, 4], [6, 8]])
    assert matrix == make_matrix()


def test_matrix_product():
    result = make_matrix() * Matrix([[5, 6], [7, 8]])
    assert result == Matrix([[19, 22], [43, 50]])


def test_sizes_are_checked():
    row = Matrix([[1, 2, 3]])
    with pytest.raises(ValueError):
        make_matrix() + row
    with pytest.raises(ValueError):
        make_matrix() * row
    assert (row * Matrix([[1], [1], [1]]))[0, 0] == 6


def test_str_and_repr():
    assert str(make_matrix()) == "1 2\n3 4"
    assert repr(make_matrix()) == "Matrix([[1, 2], [3, 4]])"


@pytest.mark.parametrize("rows", [[], [[]], [[1, 2], [3]], [["a"]], 5, None])
def test_invalid_rows_raise_error(rows):
    with pytest.raises(ValueError):
        Matrix(rows)


def test_bad_index_raises_error():
    matrix = make_matrix()
    with pytest.raises(TypeError):
        matrix[0]
    with pytest.raises(IndexError):
        matrix[5, 5]


def test_incompatible_types_give_not_implemented():
    matrix = make_matrix()
    assert matrix.__add__(1) is NotImplemented
    assert matrix.__mul__("a") is NotImplemented
    assert matrix.__eq__(1) is NotImplemented
    assert matrix != 1
    with pytest.raises(TypeError):
        matrix + 1
    with pytest.raises(TypeError):
        "a" * matrix
