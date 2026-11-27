class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class AVLtree:

    def __init__(self, arr):
        if len(arr) == 0:
            raise ValueError('Ввод пуст!')
        self.root = None
        for a in arr:
            self.add(a)

    def check_value(self, a):
        if not isinstance(a, int) or isinstance(a, bool):
            raise TypeError(f'Число не целое! Полученный ввод: {a}')

    def check_empty(self):
        if self.root is None:
            raise IndexError('Дерево пусто, удалять нечего')

    # высота и баланс

    def get_height(self, node):
        if node is None:
            return 0
        return node.height

    def update_height(self, node):
        node.height = max(self.get_height(node.left), self.get_height(node.right)) + 1

    def get_bf(self, node):
        # баланс-фактор: высота левого поддерева минус высота правого
        return self.get_height(node.left) - self.get_height(node.right)

    # повороты

    def left_rotate(self, node):
        new_node = node.right
        node.right = new_node.left
        new_node.left = node
        self.update_height(node)
        self.update_height(new_node)
        return new_node

    def right_rotate(self, node):
        new_node = node.left
        node.left = new_node.right
        new_node.right = node
        self.update_height(node)
        self.update_height(new_node)
        return new_node

    def balance(self, node):
        # проверяем узел и при необходимости восстанавливаем баланс
        self.update_height(node)
        bf = self.get_bf(node)
        if bf > 1:  # перекос влево
            if self.get_bf(node.left) < 0:  # случай "лево-право": сначала выпрямляем левого ребёнка
                node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if bf < -1:  # перекос вправо
            if self.get_bf(node.right) > 0:  # случай "право-лево": сначала выпрямляем правого ребёнка
                node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        return node

    # вставка, O(log n)

    def add(self, value):
        self.check_value(value)
        self.root = self._add(self.root, value)

    def _add(self, node, value):
        if node is None:
            return Node(value)
        if value < node.value:
            node.left = self._add(node.left, value)
        elif value > node.value:
            node.right = self._add(node.right, value)
        else:
            raise ValueError(f'Значение {value} уже есть в дереве')
        return self.balance(node)

    # удаление, O(log n)

    def remove(self, value):
        self.check_value(value)
        self.check_empty()
        self.root = self._remove(self.root, value)

    def _remove(self, node, value):
        if node is None:
            raise ValueError(f'Значения {value} нет в дереве')
        if value < node.value:
            node.left = self._remove(node.left, value)
        elif value > node.value:
            node.right = self._remove(node.right, value)
        else:
            if node.left is None:  # нет левого ребёнка: заменяем узел правым
                return node.right
            if node.right is None:  # нет правого ребёнка: заменяем узел левым
                return node.left
            # два ребёнка: ставим на место узла минимум из правого поддерева
            min_node = node.right
            while min_node.left is not None:
                min_node = min_node.left
            node.value = min_node.value
            node.right = self._remove(node.right, min_node.value)
        return self.balance(node)

    # поиск, O(log n)

    def search(self, value):
        self.check_value(value)
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            if value < node.value:
                node = node.left
            else:
                node = node.right
        return False

    # вывод

    def to_list(self):
        return self._inorder(self.root)

    def _inorder(self, node):
        if node is None:
            return []
        return self._inorder(node.left) + [node.value] + self._inorder(node.right)

    def show(self):
        # дерево, повёрнутое на бок: корень слева, правые потомки сверху, левые снизу
        self._show(self.root, 0)

    def _show(self, node, level):
        if node is None:
            return
        self._show(node.right, level + 1)
        print('    ' * level + str(node.value))
        self._show(node.left, level + 1)

# простой интерфейс для реализации этого кода пользователем

def create():
    print('Этот код будет демонстрировать работу с АВЛ-деревом')
    while True:
        try:
            your_tree = AVLtree(list(map(int, input('Заполните дерево: ').split())))
        except ValueError as e:
            print(f'Возникла ошибка: {e} Повторите ввод!')
        else:
            return your_tree

def interface(your_tree):
    print('\n_______________________________________________________________')
    print('1. Добавить число                2. Удалить число')
    print('3. Найти число                   4. Показать числа по возрастанию')
    print('5. Показать структуру дерева')
    print('0. Выйти из программы')
    choise = int(input('Выберите действие: '))

    if choise == 1:
        a = int(input('Введите добавляемое число: '))
        your_tree.add(a)
        print('Полученное дерево:', your_tree.to_list())
    elif choise == 2:
        a = int(input('Введите удаляемое число: '))
        your_tree.remove(a)
        print('Полученное дерево:', your_tree.to_list())
    elif choise == 3:
        a = int(input('Введите искомое число: '))
        if your_tree.search(a):
            print('Число есть в дереве.')
        else:
            print('Такого числа в дереве нет.')
    elif choise == 4:
        print('Числа по возрастанию:', your_tree.to_list())
    elif choise == 5:
        your_tree.show()
    elif choise == 0:
        print('Выход из программы.')
        exit()
    else:
        print('Неверный пункт меню.')


if __name__ == '__main__':
    tree = create()
    while True:
        try:
            interface(tree)
        except (TypeError, ValueError, IndexError) as e:
            print('Возникла ошибка:', e)
