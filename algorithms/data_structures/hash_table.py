"""A hash table implemented from scratch using separate chaining.

Each bucket is a list of ``(key, value)`` pairs. Python's built-in
``hash()`` is used only to pick a bucket index (via ``hash(key) %
num_buckets``); lookups within a bucket compare keys directly, so
collisions (different keys mapping to the same bucket) are resolved by
scanning the bucket's list.

The table resizes (doubles its bucket count) whenever an insertion would
push the load factor (number of entries / number of buckets) above 0.75,
which keeps buckets short and lookups close to O(1) on average.

Time complexity: O(1) average case for insertion, lookup, containment, and
deletion, assuming a reasonably uniform hash distribution. Worst case is
O(n) if many keys collide into the same bucket. Resizing is amortized
O(1) per insertion, since it happens infrequently as the table grows.
Auxiliary space complexity: O(n), for the stored entries and bucket lists.
"""
from typing import Any, Iterator, List, Tuple


_INITIAL_BUCKET_COUNT = 8
_LOAD_FACTOR_THRESHOLD = 0.75


class HashTable:
    """A mapping from hashable keys to values, backed by separate chaining."""

    def __init__(self) -> None:
        self._buckets: List[List[Tuple[Any, Any]]] = [[] for _ in range(_INITIAL_BUCKET_COUNT)]
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def _bucket_index(self, key: Any) -> int:
        return hash(key) % len(self._buckets)

    def put(self, key: Any, value: Any) -> None:
        """Insert or update the value associated with ``key``."""
        index = self._bucket_index(key)
        bucket = self._buckets[index]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > _LOAD_FACTOR_THRESHOLD:
            self._resize()

    def get(self, key: Any) -> Any:
        """Return the value associated with ``key``.

        Raises:
            KeyError: If ``key`` is not present in the table.
        """
        bucket = self._buckets[self._bucket_index(key)]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        raise KeyError(key)

    def contains(self, key: Any) -> bool:
        """Return whether ``key`` is present in the table."""
        bucket = self._buckets[self._bucket_index(key)]
        return any(existing_key == key for existing_key, _ in bucket)

    def delete(self, key: Any) -> None:
        """Remove ``key`` and its value from the table.

        Raises:
            KeyError: If ``key`` is not present in the table.
        """
        bucket = self._buckets[self._bucket_index(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self._size -= 1
                return
        raise KeyError(key)

    def _resize(self) -> None:
        """Double the bucket count and redistribute all existing entries."""
        old_entries = list(self._iter_entries())
        self._buckets = [[] for _ in range(len(self._buckets) * 2)]
        for key, value in old_entries:
            index = self._bucket_index(key)
            self._buckets[index].append((key, value))

    def _iter_entries(self) -> Iterator[Tuple[Any, Any]]:
        for bucket in self._buckets:
            yield from bucket

    def __contains__(self, key: Any) -> bool:
        return self.contains(key)

    def __getitem__(self, key: Any) -> Any:
        return self.get(key)

    def __setitem__(self, key: Any, value: Any) -> None:
        self.put(key, value)

    def __delitem__(self, key: Any) -> None:
        self.delete(key)
