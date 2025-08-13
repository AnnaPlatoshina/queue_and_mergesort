import time
import random


def merge_sort(arr):
    """Реализация сортировки слиянием"""
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


def bubble_sort(arr):
    """Реализация сортировки пузырьком для сравнения"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def test_sorting_algorithms():
    """Тестирование и сравнение времени выполнения сортировок"""
    sizes = [10, 100, 1000]

    for size in sizes:
        print(f"\nТестирование на списке из {size} элементов:")
        arr = [random.randint(0, 1000) for _ in range(size)]

        # Копируем массив для каждой сортировки
        arr_merge = arr.copy()
        arr_bubble = arr.copy()

        # Сортировка слиянием
        start_time = time.time()
        merge_sort(arr_merge)
        merge_time = time.time() - start_time
        print(f"Сортировка слиянием: {merge_time:.6f} секунд")

        # Сортировка пузырьком
        if size <= 1000:  # Для больших размеров может занять слишком много времени
            start_time = time.time()
            bubble_sort(arr_bubble)
            bubble_time = time.time() - start_time
            print(f"Сортировка пузырьком: {bubble_time:.6f} секунд")
            print(f"Отношение времени (пузырек/слияние): {bubble_time / merge_time:.2f}")
        else:
            print("Сортировка пузырьком пропущена для больших размеров")