# Функция, реализующая сортировку пузырьком
def bubble_sort(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr)-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# простой интерфейс для реализации этого кода пользователем
def interface():
    print('Этот код будет демонстрировать работу сортировки пузырьком')
    while True:
        try:
            arr = list(map(int, input('Заполните массив: ').split()))
            if len(arr) == 0:
                raise ValueError('Ввод пуст!')
        except ValueError as e:
            print(f'Возникла ошибка: {e} Повторите ввод!')
        else:
            print('Отсортированный массив:', bubble_sort(arr))
            break

if __name__ == '__main__':
    interface()
