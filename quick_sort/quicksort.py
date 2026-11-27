def quick_sort(arr, l, r):
    if l >= r:
        return arr
    pivot = arr[r]
    i = l - 1
    for j in range(l, r):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[r] = arr[r], arr[i+1]
    quick_sort(arr, l, i)      # левая часть
    quick_sort(arr, i+2, r)    # правая часть
    return arr

# простой интерфейс для реализации этого кода пользователем
def interface():
    print('Этот код будет демонстрировать работу быстрой сортировки')
    while True:
        try:
            arr = list(map(int, input('Заполните массив: ').split()))
            if len(arr) == 0:
                raise ValueError('Ввод пуст!')
        except ValueError as e:
            print(f'Возникла ошибка: {e} Повторите ввод!')
        else:
            print('Отсортированный массив:', quick_sort(arr, 0, len(arr) - 1))
            break

if __name__ == '__main__':
    interface()
