from hashtable import HashTable

def test_init_():
    table = HashTable()
    assert table.size == 0
    assert len(table.buckets) == 8

def test_add():
    table = HashTable()
    ans = table.add(1, 10)
    assert ans is True
    assert table.size == 1
    assert table.find(1) == 10

def test_add_existing_key():
    table = HashTable()
    table.add(1, 10)
    ans = table.add(1, 20)
    assert ans is False
    assert table.size == 1
    assert table.find(1) == 20

def test_add_collision():
    table = HashTable()
    table.add(1, 10)
    table.add(9, 90)  # 1 % 8 == 9 % 8, оба ключа попадают в один бакет
    assert table.size == 2
    assert len(table.buckets[1]) == 2
    assert table.find(1) == 10
    assert table.find(9) == 90

def test_remove():
    table = HashTable()
    table.add(1, 10)
    ans = table.remove(1)
    assert ans is True
    assert table.size == 0
    assert table.find(1) is None

def test_remove_missing():
    table = HashTable()
    table.add(1, 10)
    ans = table.remove(2)
    assert ans is False
    assert table.size == 1

def test_remove_collision():
    table = HashTable()
    table.add(1, 10)
    table.add(9, 90)
    table.remove(1)
    assert table.size == 1
    assert table.find(1) is None
    assert table.find(9) == 90

def test_find():
    table = HashTable()
    table.add(1, 10)
    table.add(2, 0)
    ans1 = table.find(1)
    ans2 = table.find(2)
    ans3 = table.find(3)
    assert ans1 == 10
    assert ans2 == 0
    assert ans3 is None

def test_resize():
    table = HashTable()
    for key in range(8):
        table.add(key, key * 10)
    assert len(table.buckets) == 16
    assert table.size == 8
