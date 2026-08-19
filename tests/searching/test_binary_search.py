from algorithms.searching.binary_search import binary_search


def test_empty_list():
    assert binary_search([], 5) == -1


def test_single_element_found():
    assert binary_search([7], 7) == 0


def test_single_element_not_found():
    assert binary_search([7], 3) == -1


def test_found_middle():
    assert binary_search([1, 2, 3, 4, 5, 6], 4) == 3


def test_found_first_and_last():
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 1) == 0
    assert binary_search(arr, 5) == 4


def test_missing_target():
    assert binary_search([10, 20, 30], 25) == -1


def test_missing_target_below_range():
    assert binary_search([10, 20, 30], 5) == -1


def test_missing_target_above_range():
    assert binary_search([10, 20, 30], 100) == -1


def test_duplicates_returns_a_valid_index():
    arr = [1, 3, 3, 3, 5]
    index = binary_search(arr, 3)
    assert arr[index] == 3
