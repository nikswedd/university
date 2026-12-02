import random
import time


def bubble_sort(a):
    n = len(a)
    for end in range(n - 1, 0, -1):
        changed = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                changed = True
        if not changed:
            break
    return a


def shaker_sort(a):
    left, right = 0, len(a) - 1
    while left < right:
        last = left
        for i in range(left, right):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                last = i
        right = last
        if left >= right:
            break
        last = right
        for i in range(right, left, -1):
            if a[i - 1] > a[i]:
                a[i - 1], a[i] = a[i], a[i - 1]
                last = i
        left = last
    return a


def insertion_sort(a):
    for i in range(1, len(a)):
        value = a[i]
        j = i - 1
        while j >= 0 and a[j] > value:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = value
    return a


def selection_sort(a):
    for i in range(len(a) - 1):
        minimum = i
        for j in range(i + 1, len(a)):
            if a[j] < a[minimum]:
                minimum = j
        if minimum != i:
            a[i], a[minimum] = a[minimum], a[i]
    return a


def shell_sort(a):
    gap = len(a) // 2
    while gap > 0:
        for i in range(gap, len(a)):
            value = a[i]
            j = i
            while j >= gap and a[j - gap] > value:
                a[j] = a[j - gap]
                j -= gap
            a[j] = value
        gap //= 2
    return a


def gnome_sort(a):
    i = 1
    while i < len(a):
        if i == 0 or a[i - 1] <= a[i]:
            i += 1
        else:
            a[i - 1], a[i] = a[i], a[i - 1]
            i -= 1
    return a


def binary_insertion_sort(a):
    for i in range(1, len(a)):
        value = a[i]
        left, right = 0, i
        while left < right:
            middle = (left + right) // 2
            if a[middle] <= value:
                left = middle + 1
            else:
                right = middle
        j = i
        while j > left:
            a[j] = a[j - 1]
            j -= 1
        a[left] = value
    return a


def quick_sort(a):
    if len(a) < 2:
        return a

    stack = [(0, len(a) - 1)]
    while stack:
        left, right = stack.pop()

        while left < right:
            middle = (left + right) // 2
            x, y, z = a[left], a[middle], a[right]
            if x > y:
                x, y = y, x
            if y > z:
                y, z = z, y
            if x > y:
                x, y = y, x
            pivot = y
            i, j = left, right

            while i <= j:
                while a[i] < pivot:
                    i += 1
                while a[j] > pivot:
                    j -= 1
                if i <= j:
                    a[i], a[j] = a[j], a[i]
                    i += 1
                    j -= 1

            if j - left < right - i:
                if i < right:
                    stack.append((i, right))
                right = j
            else:
                if left < j:
                    stack.append((left, j))
                left = i

    return a


def task():
    a = list(map(int, input().split()))

    print('Пузырьковая:', bubble_sort(a[:]))
    print('Шейкерная:', shaker_sort(a[:]))
    print('Вставками:', insertion_sort(a[:]))
    print('Выбором:', selection_sort(a[:]))
    print('Шелла:', shell_sort(a[:]))
    print('Гномья:', gnome_sort(a[:]))
    print('Быстрая:', quick_sort(a[:]))
    print('Вставками с бинарным поиском:', binary_insertion_sort(a[:]))

    small = [random.randint(-1000, 1000) for _ in range(100)]
    large = [random.randint(-1000, 1000) for _ in range(1000000)]
    algorithms = [bubble_sort, shaker_sort, insertion_sort, selection_sort,
                  shell_sort, gnome_sort, binary_insertion_sort, quick_sort]

    print('Время сортировки 100 элементов:')
    for algorithm in algorithms:
        data = small[:]
        start = time.perf_counter()
        algorithm(data)
        print(algorithm.__name__, round(time.perf_counter() - start, 6), 'с')

    print('Время сортировки 1000000 элементов:')
    for algorithm in (shell_sort, quick_sort):
        data = large[:]
        start = time.perf_counter()
        algorithm(data)
        print(algorithm.__name__, round(time.perf_counter() - start, 6), 'с')


task()
