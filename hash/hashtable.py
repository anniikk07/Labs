class HashTable:
    def __init__(self):
        self.buckets = [[]for _ in range(8)]
        self.size = 0

    def check_value(self, a):
        if not isinstance(a, int) or isinstance(a, bool):
            raise TypeError(f'Число не целое! Полученный ввод: {a}')

    def my_hash(self, key):
        self.check_value(key)
        return key % len(self.buckets)

    def add(self, key, value):
        self.check_value(value)
        ind = self.my_hash(key)
        chain = self.buckets[ind]
        for pair in chain:
            if pair[0] == key:
                pair[1] = value
                return False
        chain.append([key, value])
        self.size += 1
        if self.size >= 0.8 * len(self.buckets):
            self.resize()
        return True

    def remove(self, key):
        ind = self.my_hash(key)
        chain = self.buckets[ind]
        for pair in chain:
            if pair[0] == key:
                chain.remove(pair)
                self.size -= 1
                return True
        return False

    def find(self, key):
        ind = self.my_hash(key)
        chain = self.buckets[ind]
        for pair in chain:
            if pair[0] == key:
                return pair[1]
        return None

    def resize(self):
        old_buckets = self.buckets
        self.buckets = [[] for _ in range(len(old_buckets) * 2)]
        for chain in old_buckets:
            for pair in chain:
                ind = self.my_hash(pair[0])
                self.buckets[ind].append(pair)

# простой интерфейс для реализации этого кода пользователем

def interface(your_table):
    print('\n_______________________________________________________________')
    print('1. Добавить пару (ключ, значение)    2. Удалить пару по ключу')
    print('3. Найти значение по ключу           4. Показать таблицу')
    print('0. Выйти из программы')
    choise = int(input('Выберите действие: '))

    if choise == 1:
        key = int(input('Введите ключ: '))
        value = int(input('Введите значение: '))
        if your_table.add(key, value):
            print('Пара добавлена.')
        else:
            print('Такой ключ уже был, значение перезаписано.')
    elif choise == 2:
        key = int(input('Введите ключ: '))
        if your_table.remove(key):
            print('Пара удалена.')
        else:
            print('Такого ключа в таблице нет.')
    elif choise == 3:
        key = int(input('Введите ключ: '))
        ans = your_table.find(key)
        if ans is None:
            print('Такого ключа в таблице нет.')
        else:
            print('Найденное значение:', ans)
    elif choise == 4:
        print(f'Элементов: {your_table.size}, бакетов: {len(your_table.buckets)}')
        for i in range(len(your_table.buckets)):
            print(i, ':', your_table.buckets[i])
    elif choise == 0:
        print('Выход из программы.')
        exit()
    else:
        print('Неверный пункт меню.')


if __name__ == '__main__':
    print('Этот код будет демонстрировать работу с хэш-таблицей')
    table = HashTable()
    while True:
        try:
            interface(table)
        except (TypeError, ValueError, IndexError) as e:
            print('Возникла ошибка:', e)
