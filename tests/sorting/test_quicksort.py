from algorithms.sorting.quicksort import quicksort


def test_empty_list():
    assert quicksort([]) == []


def test_unsorted_list():
    assert quicksort([3, 1, 2, 5, 4]) == [1, 2, 3, 4, 5]


def test_duplicates():
    assert quicksort([5, 1, 5, 3, 3, 2]) == [1, 2, 3, 3, 5, 5]


def test_negative_values():
    assert quicksort([3, -1, -5, 0, 2]) == [-5, -1, 0, 2, 3]


def test_already_sorted():
    assert quicksort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_reverse_sorted():
    assert quicksort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_does_not_modify_input():
    original = [3, 1, 2]
    quicksort(original)
    assert original == [3, 1, 2]


def test_returns_new_list():
    original = [1]
    assert quicksort(original) is not original
