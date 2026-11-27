class Graph:
    def __init__(self, vertices):
        if len(vertices) == 0:
            raise ValueError('Ввод пуст!')
        if len(set(vertices)) != len(vertices):
            raise ValueError('Названия вершин не должны повторяться!')
        self.vertices = vertices
        self.size = len(vertices)
        self.matrix = [[0 for _ in range(self.size)] for _ in range(self.size)]

    def check_vertex(self, v):
        if v not in self.vertices:
            raise ValueError(f'Вершины {v} нет в графе')

    def add_edge(self, a, b):
        self.check_vertex(a)
        self.check_vertex(b)
        i = self.vertices.index(a)
        j = self.vertices.index(b)
        self.matrix[i][j] = 1
        self.matrix[j][i] = 1

    def to_dot(self):
        lines = ['graph G {']
        for v in self.vertices:
            lines.append(f'    "{v}";')
        for i in range(self.size):
            for j in range(i, self.size):
                if self.matrix[i][j] == 1:
                    lines.append(f'    "{self.vertices[i]}" -- "{self.vertices[j]}";')
        lines.append('}')
        return '\n'.join(lines)

def read_graph(filename):
    with open(filename, encoding='utf-8') as f:
        graph = Graph(f.readline().split())
        for line in f:
            a, b = line.split()
            graph.add_edge(a, b)
    return graph

# простой интерфейс для реализации этого кода пользователем

def create():
    print('Этот код будет демонстрировать работу с графом (матрица смежности)')
    while True:
        try:
            your_graph = read_graph(input('Введите имя файла с графом: '))
        except FileNotFoundError:
            print('Файл не найден! Повторите ввод!')
        except ValueError as e:
            print(f'Возникла ошибка: {e} Повторите ввод!')
        else:
            return your_graph

def interface(your_graph):
    print('\n_______________________________________________________________')
    print('1. Показать матрицу смежности    2. Сохранить граф в формате DOT')
    print('0. Выйти из программы')
    choise = int(input('Выберите действие: '))

    if choise == 1:
        v = your_graph.vertices
        print('Матрица смежности:')
        print(' ', *v)
        for i in range(your_graph.size):
            print(v[i], *your_graph.matrix[i])
        print('Так она хранится в памяти:', your_graph.matrix)
    elif choise == 2:
        with open('graph.dot', 'w', encoding='utf-8') as f:
            f.write(your_graph.to_dot())
        print('Граф сохранён в файл graph.dot')
    elif choise == 0:
        print('Выход из программы.')
        exit()
    else:
        print('Неверный пункт меню.')


if __name__ == '__main__':
    graph = create()
    while True:
        try:
            interface(graph)
        except (TypeError, ValueError, IndexError) as e:
            print('Возникла ошибка:', e)
