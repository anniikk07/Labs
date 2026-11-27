import pytest
from avltree import AVLtree

def test_init_():
    tree = AVLtree([5])
    assert tree.to_list() == [5]

def test_init_empty():
    with pytest.raises(ValueError):
        AVLtree([])

def test_add_single():
    tree = AVLtree([5])
    tree.add(3)
    assert tree.to_list() == [3, 5]

def test_add_keeps_order():
    tree = AVLtree([10])
    for x in [5, 15, 3, 7]:
        tree.add(x)
    assert tree.to_list() == [3, 5, 7, 10, 15]

def test_add_rotation_ll():
    tree = AVLtree([30])
    for x in [20, 10]:
        tree.add(x)
    assert tree.to_list() == [10, 20, 30]
    assert tree.root.value == 20

def test_add_rotation_rr():
    tree = AVLtree([10])
    for x in [20, 30]:
        tree.add(x)
    assert tree.to_list() == [10, 20, 30]
    assert tree.root.value == 20

def test_add_rotation_lr():
    tree = AVLtree([30])
    for x in [10, 20]:
        tree.add(x)
    assert tree.to_list() == [10, 20, 30]
    assert tree.root.value == 20

def test_add_rotation_rl():
    tree = AVLtree([10])
    for x in [30, 20]:
        tree.add(x)
    assert tree.to_list() == [10, 20, 30]
    assert tree.root.value == 20

def test_search_found():
    tree = AVLtree([10])
    for x in [5, 15]:
        tree.add(x)
    assert tree.search(10) is True
    assert tree.search(5) is True

def test_search_not_found():
    tree = AVLtree([10])
    for x in [5, 15]:
        tree.add(x)
    assert tree.search(99) is False
    assert tree.search(7) is False
