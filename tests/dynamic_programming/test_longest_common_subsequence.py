from algorithms.dynamic_programming.longest_common_subsequence import (
    longest_common_subsequence,
)


def _is_subsequence(candidate, sequence):
    it = iter(sequence)
    return all(item in it for item in candidate)


def test_both_empty():
    assert longest_common_subsequence("", "") == []


def test_one_empty():
    assert longest_common_subsequence("abc", "") == []
    assert longest_common_subsequence("", "abc") == []


def test_identical_sequences():
    assert longest_common_subsequence("abc", "abc") == list("abc")


def test_no_common_elements():
    assert longest_common_subsequence("abc", "xyz") == []


def test_standard_example():
    result = longest_common_subsequence("ABCBDAB", "BDCABA")
    assert len(result) == 4
    assert _is_subsequence(result, "ABCBDAB")
    assert _is_subsequence(result, "BDCABA")


def test_result_is_valid_subsequence_of_both_inputs():
    a, b = "AGGTAB", "GXTXAYB"
    result = longest_common_subsequence(a, b)
    assert len(result) == 4
    assert _is_subsequence(result, a)
    assert _is_subsequence(result, b)
