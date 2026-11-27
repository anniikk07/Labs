from LRUCache import LRUCache

def test_init_():
    cache = LRUCache(2)
    assert cache.capacity == 2
    assert len(cache.cache) == 0

def test_add():
    cache = LRUCache(2)
    ans = cache.add(1, 10)
    assert ans is True
    assert cache.find_by_key(1) == 10

def test_add_existing_key():
    cache = LRUCache(2)
    cache.add(1, 10)
    ans = cache.add(1, 20)
    assert ans is False
    assert cache.find_by_key(1) == 20
    assert len(cache.cache) == 1

def test_find_by_key():
    cache = LRUCache(2)
    cache.add(1, 10)
    ans = cache.find_by_key(1)
    n = cache.find_by_key(2)
    assert ans == 10
    assert n is None

def test_eviction():
    cache = LRUCache(2)
    cache.add(1, 10)
    cache.add(2, 20)
    cache.add(3, 30)  # кеш полон, вытесняется самый давний ключ 1
    assert cache.find_by_key(1) is None
    assert cache.find_by_key(2) == 20
    assert cache.find_by_key(3) == 30

def test_find_updates_order():
    cache = LRUCache(2)
    cache.add(1, 10)
    cache.add(2, 20)
    cache.find_by_key(1)  # чтение делает ключ 1 свежим, давним становится 2
    cache.add(3, 30)
    assert cache.find_by_key(2) is None
    assert cache.find_by_key(1) == 10


