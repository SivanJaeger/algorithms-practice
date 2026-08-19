from algorithms.sorting.merge_sort import merge_sort


def test_empty_list():
    assert merge_sort([]) == []


def test_unsorted_list():
    assert merge_sort([3, 1, 2, 5, 4]) == [1, 2, 3, 4, 5]


def test_duplicates():
    assert merge_sort([5, 1, 5, 3, 3, 2]) == [1, 2, 3, 3, 5, 5]


def test_negative_values():
    assert merge_sort([3, -1, -5, 0, 2]) == [-5, -1, 0, 2, 3]


def test_already_sorted():
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_reverse_sorted():
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_does_not_modify_input():
    original = [3, 1, 2]
    merge_sort(original)
    assert original == [3, 1, 2]


def test_returns_new_list():
    original = [1]
    assert merge_sort(original) is not original
