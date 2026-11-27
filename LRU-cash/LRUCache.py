class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.check_capacity(capacity)
        self.capacity = capacity
        self.cache = dict()
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def check_value(self, a):
        if not isinstance(a, int) or isinstance(a, bool):
            raise TypeError(f'Число не целое! Полученный ввод: {a}')

    def check_capacity(self, capacity):
        self.check_value(capacity)
        if capacity <= 0:
            raise ValueError(f'Ёмкость должна быть больше 0!')

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        return node

    def add_node(self, node):
        first = self.head.next
        node.prev = self.head
        node.next = first
        first.prev = node
        self.head.next = node

    def find_by_key(self, key):
        self.check_value(key)
        if key in self.cache:
            node = self.cache[key]
            self.remove_node(node)
            self.add_node(node) # чтобы он стал последним использованным
            return node.value
        return None

    def add(self, key, value):
        self.check_value(key)
        self.check_value(value)
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.remove_node(node)
            self.add_node(node) # чтобы он стал последним использованным
            return False
        else:
            if self.capacity == len(self.cache):
                lru = self.tail.prev
                self.remove_node(lru)
                del self.cache[lru.key]
            node = Node(key, value)
            self.add_node(node)
            self.cache[key] = node
            return True

# простой интерфейс для реализации этого кода пользователем

def create():
    print('Этот код будет демонстрировать работу с LRU-кешем')
    while True:
        try:
            your_cache = LRUCache(int(input('Введите ёмкость кеша: ')))
        except (TypeError, ValueError) as e:
            print(f'Возникла ошибка: {e} Повторите ввод!')
        else:
            return your_cache

def interface(your_cache):
    print('\n_______________________________________________________________')
    print('1. Добавить пару (ключ, значение)    2. Найти значение по ключу')
    print('3. Показать кеш                      4. Показать словарь')
    print('0. Выйти из программы')
    choise = int(input('Выберите действие: '))

    if choise == 1:
        key = int(input('Введите ключ: '))
        value = int(input('Введите значение: '))
        if your_cache.add(key, value):
            print('Пара добавлена.')
        else:
            print('Такой ключ уже был, значение обновлено.')
    elif choise == 2:
        key = int(input('Введите ключ: '))
        ans = your_cache.find_by_key(key)
        if ans is None:
            print('Такого ключа в кеше нет.')
        else:
            print('Найденное значение:', ans)
    elif choise == 3:
        print(f'Элементов: {len(your_cache.cache)} из {your_cache.capacity}')
        print('От самого свежего к самому давнему:')
        node = your_cache.head.next
        while node is not your_cache.tail:
            print(f'{node.key}: {node.value}')
            node = node.next
    elif choise == 4:
        print('Словарь (ключ: значение):')
        result = {}
        for key, node in your_cache.cache.items():
            result[key] = node.value
        print(result)
    elif choise == 0:
        print('Выход из программы.')
        exit()
    else:
        print('Неверный пункт меню.')


if __name__ == '__main__':
    cache = create()
    while True:
        try:
            interface(cache)
        except (TypeError, ValueError, IndexError) as e:
            print('Возникла ошибка:', e)
