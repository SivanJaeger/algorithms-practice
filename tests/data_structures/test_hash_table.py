import pytest

from algorithms.data_structures.hash_table import HashTable


def test_insert_and_get():
    table = HashTable()
    table.put("a", 1)
    assert table.get("a") == 1


def test_update_existing_key():
    table = HashTable()
    table.put("a", 1)
    table.put("a", 2)
    assert table.get("a") == 2
    assert len(table) == 1


def test_missing_key_raises_key_error():
    table = HashTable()
    with pytest.raises(KeyError):
        table.get("missing")


def test_contains():
    table = HashTable()
    table.put("a", 1)
    assert table.contains("a") is True
    assert table.contains("b") is False


def test_delete():
    table = HashTable()
    table.put("a", 1)
    table.delete("a")
    assert table.contains("a") is False
    assert len(table) == 0


def test_delete_missing_key_raises_key_error():
    table = HashTable()
    with pytest.raises(KeyError):
        table.delete("missing")


def test_len_tracks_number_of_entries():
    table = HashTable()
    assert len(table) == 0
    table.put("a", 1)
    table.put("b", 2)
    assert len(table) == 2
    table.delete("a")
    assert len(table) == 1


def test_handles_collisions_in_same_bucket():
    # For small non-negative ints, hash(n) == n, so with the initial 8
    # buckets these two keys are guaranteed to collide (0 % 8 == 8 % 8).
    table = HashTable()
    table.put(0, "first")
    table.put(8, "second")
    assert table.get(0) == "first"
    assert table.get(8) == "second"
    table.delete(0)
    assert table.contains(0) is False
    assert table.get(8) == "second"


def test_resizes_when_load_factor_exceeded():
    table = HashTable()
    initial_bucket_count = len(table._buckets)
    for i in range(initial_bucket_count):
        table.put(f"key{i}", i)
    assert len(table._buckets) > initial_bucket_count
    for i in range(initial_bucket_count):
        assert table.get(f"key{i}") == i


def test_dict_style_access():
    table = HashTable()
    table["a"] = 1
    assert table["a"] == 1
    assert "a" in table
    del table["a"]
    assert "a" not in table
