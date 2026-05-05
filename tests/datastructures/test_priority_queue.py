"""
Tests for priority queue
"""

import pytest

from algopy.datastructures.priority_queue import PriorityQueue


@pytest.fixture
def test_queue_ascending():
    return PriorityQueue(True)


@pytest.fixture
def test_queue_descending():
    return PriorityQueue(False)


def test_construction():
    new_queue = PriorityQueue()
    assert isinstance(new_queue, PriorityQueue)

    ascending_queue = PriorityQueue(True)
    descending_queue = PriorityQueue(False)

    assert ascending_queue._ascending
    assert not descending_queue._ascending


def test_insertion(test_queue_ascending, test_queue_descending):
    # Ascending
    assert len(test_queue_ascending) == 0
    test_queue_ascending.insert("a", 1)
    assert len(test_queue_ascending) == 1
    test_queue_ascending.insert("b", 2)
    assert len(test_queue_ascending) == 2
    # Descending
    assert len(test_queue_descending) == 0
    test_queue_descending.insert("a", 1)
    assert len(test_queue_descending) == 1
    test_queue_descending.insert("b", 2)
    assert len(test_queue_descending) == 2


def test_pop(test_queue_ascending, test_queue_descending):
    # Ascending
    assert len(test_queue_ascending) == 0
    test_queue_ascending.insert("a", 1)
    assert len(test_queue_ascending) == 1
    test_queue_ascending.insert("b", 2)
    assert len(test_queue_ascending) == 2
    test_item = test_queue_ascending.pop()
    assert len(test_queue_ascending) == 1
    assert test_item == "a"
    # Descending
    assert len(test_queue_descending) == 0
    test_queue_descending.insert("a", 1)
    assert len(test_queue_descending) == 1
    test_queue_descending.insert("b", 2)
    assert len(test_queue_descending) == 2
    test_item = test_queue_descending.pop()
    assert len(test_queue_descending) == 1
    assert test_item == "b"


def test_multiple_insert_pop(test_queue_ascending, test_queue_descending):
    test_queue_ascending.insert("a", 5)
    test_queue_ascending.insert("b", 10)
    test_queue_ascending.insert("c", 3)
    test_queue_ascending.insert("d", 4)
    test_queue_ascending.insert("e", 2)
    test_queue_ascending.insert("f", 11)
    test_queue_ascending.insert("g", 1)
    test_queue_ascending.insert("h", 9)
    assert list(test_queue_ascending) == ["g", "e", "c", "d", "a", "h", "b", "f"]
    test_queue_descending.insert("a", 5)
    test_queue_descending.insert("b", 10)
    test_queue_descending.insert("c", 3)
    test_queue_descending.insert("d", 4)
    test_queue_descending.insert("e", 2)
    test_queue_descending.insert("f", 11)
    test_queue_descending.insert("g", 1)
    test_queue_descending.insert("h", 9)
    assert list(test_queue_descending) == ["g", "e", "c", "d", "a", "h", "b", "f"][::-1]
