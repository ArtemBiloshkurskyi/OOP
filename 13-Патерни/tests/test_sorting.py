import pytest

from sort_strategies import BubbleSort, InsertionSort, MergeSort, SortStrategy
from sorter import CountingStrategy, Sorter

STRATEGIES = [BubbleSort, InsertionSort, MergeSort]
CASES = [[], [1], [3, 1, 2], [5, 4, 3, 2, 1], [2, 2, 1, 1], [1, 2, 3]]


@pytest.mark.parametrize("strategy", STRATEGIES)
@pytest.mark.parametrize("items", CASES)
def test_every_strategy_sorts(strategy, items):
    assert Sorter(strategy()).sort(items) == sorted(items)


def test_input_is_not_changed():
    items = [3, 1, 2]
    Sorter(MergeSort()).sort(items)
    assert items == [3, 1, 2]


def test_strategy_can_be_changed_at_runtime():
    sorter = Sorter(BubbleSort())
    assert sorter.sort([2, 1]) == [1, 2]
    sorter.set_strategy(MergeSort())
    assert sorter.sort([3, 2, 1]) == [1, 2, 3]


def test_counting_strategy_counts_comparisons():
    counting = CountingStrategy(BubbleSort())
    assert Sorter(counting).sort([3, 2, 1]) == [1, 2, 3]
    assert counting.comparisons == 3


def test_counting_boundaries():
    counting = CountingStrategy(InsertionSort())
    counting.sort([])
    assert counting.comparisons == 0
    counting.sort([1, 2, 3, 4])
    assert counting.comparisons == 3


def test_counting_resets_each_time():
    counting = CountingStrategy(MergeSort())
    counting.sort([2, 1])
    first = counting.comparisons
    counting.sort([2, 1])
    assert counting.comparisons == first


def test_custom_strategy_without_changing_sorter():
    class Reverse(SortStrategy):
        def sort(self, items):
            return sorted(items, reverse=True)

    assert Sorter(Reverse()).sort([1, 3, 2]) == [3, 2, 1]


def test_invalid_strategy():
    with pytest.raises(TypeError):
        Sorter("bubble")
    with pytest.raises(TypeError):
        CountingStrategy("bubble")
