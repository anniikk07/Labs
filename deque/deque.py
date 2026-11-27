import numpy as np

class Deque:

    def __init__(self, arr):
        if len(arr) == 0:
            raise ValueError('Ввод пуст!')
        self.size = len(arr)
        self.capacity = max(self.size*2, 1)
        self.my_arr = np.zeros(self.capacity, dtype=np.int32)
        self.head = 0
        for i in range(self.size):
            self.check_value(arr[i])
            self.my_arr[i] = arr[i]
        self.tail = self.size % self.capacity  # позиция следующего свободного места

    def check_value(self, a):
        if not isinstance(a, (int, np.integer)) or isinstance(a, bool):
            raise TypeError(f'Число не целое! Полученный ввод: {a}')

    def check_index(self, index):
        self.check_value(index)
        if 0 > index or index >= self.size:
            raise IndexError(f'Индекс вне диапазона: [0, {self.size-1}]')

    def check_empty(self):
        if self.size == 0:
            raise IndexError('Дек пуст, удалять нечего')

    def resize(self):
        new_capacity = self.capacity * 2
        new_arr = np.zeros(new_capacity, dtype=np.int32)
        for i in range(self.size):
            new_arr[i] = self.my_arr[(self.head + i) % self.capacity]
        self.my_arr = new_arr
        self.capacity = new_capacity
        self.head = 0
        self.tail = self.size

    def add_to_head(self, a):
        self.check_value(a)
        if self.size == self.capacity:  # место закончилось
            self.resize()
        self.head = (self.head - 1) % self.capacity
        self.my_arr[self.head] = a
        self.size += 1

    def add_to_tail(self, a):
        self.check_value(a)
        if self.size == self.capacity:  # место закончилось
            self.resize()
        self.my_arr[self.tail] = a
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1

    def remove_from_head(self):
        self.check_empty()
        ans = int(self.my_arr[self.head])
        self.my_arr[self.head] = 0
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return ans

    def remove_from_tail(self):
        self.check_empty()
        self.tail = (self.tail - 1) % self.capacity
        ans = int(self.my_arr[self.tail])
        self.my_arr[self.tail] = 0
        self.size -= 1
        return ans

    def find_by_index(self, index):
        self.check_index(index)
        ans = int(self.my_arr[(self.head + index) % self.capacity])
        return ans

    def show(self):
        return [int(self.my_arr[(self.head + i) % self.capacity]) for i in range(self.size)]

    def __eq__(self, other):
        return self.show() == list(other)

# простой интерфейс для реализации этого кода пользователем

def create():
    print('Этот код будет демонстрировать работу с деком')
    while True:
        try:
            your_deque = Deque(list(map(int, input('Заполните дек: ').split())))
        except ValueError as e:
            print(f'Возникла ошибка: {e} Повторите ввод!')
        else:
            return your_deque

def interface(your_deque):
    print('\n_______________________________________________________________')
    print('1. Добавить число в начало       2. Добавить число в конец')
    print('3. Удалить число из начала       4. Удалить число из конца')
    print('5. Найти число по индексу        6. Показать дек')
    print('0. Выйти из программы')
    choise = int(input('Выберите действие: '))

    if choise == 1:
        a = int(input('Введите добавляемое число: '))
        your_deque.add_to_head(a)
        print('Полученный дек:', your_deque.show())
    elif choise == 2:
        a = int(input('Введите добавляемое число: '))
        your_deque.add_to_tail(a)
        print('Полученный дек:', your_deque.show())
    elif choise == 3:
        ans = your_deque.remove_from_head()
        print('Удалённое число:', ans)
        print('Полученный дек:', your_deque.show())
    elif choise == 4:
        ans = your_deque.remove_from_tail()
        print('Удалённое число:', ans)
        print('Полученный дек:', your_deque.show())
    elif choise == 5:
        index = int(input('Введите индекс: '))
        ans = your_deque.find_by_index(index)
        print('Найденное число:', ans)
    elif choise == 6:
        print('Текущий дек:', your_deque.show())
    elif choise == 0:
        print('Выход из программы.')
        exit()
    else:
        print('Неверный пункт меню.')


if __name__ == '__main__':
    deque = create()
    while True:
        try:
            interface(deque)
        except (TypeError, ValueError, IndexError) as e:
            print('Возникла ошибка:', e)
