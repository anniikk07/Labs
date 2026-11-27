import pytest
from deque import Deque


# __init__

def test_init_one_element():
    d = Deque([1])
    assert d.size == 1
    assert d.show() == [1]


def test_init_ten_elements():
    d = Deque([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert d.size == 10
    assert d.show() == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def test_init_empty():
    with pytest.raises(ValueError):
        Deque([])


# resize (место закончилось, ёмкость удваивается)

def test_resize_on_add_to_tail():
    d = Deque([1])             # ёмкость 2
    d.add_to_tail(2)
    d.add_to_tail(3)           # здесь срабатывает resize
    assert d.show() == [1, 2, 3]


def test_resize_on_add_to_head():
    d = Deque([1])
    d.add_to_head(2)
    d.add_to_head(3)           # здесь срабатывает resize
    assert d.show() == [3, 2, 1]


# add_to_head

def test_add_to_head_single():
    d = Deque([1])
    d.add_to_head(7)
    assert d.show() == [7, 1]


def test_add_to_head_multiple():
    d = Deque([1])
    d.add_to_head(2)
    d.add_to_head(3)
    assert d.show() == [3, 2, 1]


# add_to_tail

def test_add_to_tail_single():
    d = Deque([1])
    d.add_to_tail(99)
    assert d.show() == [1, 99]


def test_add_to_tail_multiple():
    d = Deque([4])
    d.add_to_tail(5)
    d.add_to_tail(6)
    assert d.show() == [4, 5, 6]


# remove_from_head

def test_remove_from_head_two_elements():
    d = Deque([11, 22])
    assert d.remove_from_head() == 11
    assert d.show() == [22]


def test_remove_from_head_all():
    d = Deque([100, 200])
    assert d.remove_from_head() == 100
    assert d.remove_from_head() == 200
    assert d.show() == []


# remove_from_tail

def test_remove_from_tail_two_elements():
    d = Deque([33, 44])
    assert d.remove_from_tail() == 44
    assert d.show() == [33]


def test_remove_from_tail_all():
    d = Deque([300, 400])
    assert d.remove_from_tail() == 400
    assert d.remove_from_tail() == 300
    assert d.show() == []


def test_remove_from_empty():
    d = Deque([1])
    d.remove_from_head()
    with pytest.raises(IndexError):
        d.remove_from_head()
    with pytest.raises(IndexError):
        d.remove_from_tail()


# find_by_index

def test_find_by_index_basic():
    d = Deque([10, 20, 30])
    assert d.find_by_index(0) == 10
    assert d.find_by_index(2) == 30


def test_find_by_index_after_head_shift():
    d = Deque([5, 6, 7])
    d.remove_from_head()       # теперь [6, 7]
    assert d.find_by_index(0) == 6
    assert d.find_by_index(1) == 7


# show

def test_show_empty():
    d = Deque([1])
    d.remove_from_head()
    assert d.show() == []


def test_show_after_operations():
    d = Deque([8])
    d.add_to_head(9)
    d.add_to_tail(10)
    assert d.show() == [9, 8, 10]
