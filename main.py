from queue import Queue, process_tasks
from mergesort import merge_sort, test_sorting_algorithms


def demo_queue():
    print("Демонстрация работы очереди:")
    q = Queue()
    print(f"Очередь пуста? {q.is_empty()}")

    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)

    print(f"Очередь: {q}")
    print(f"Первый элемент: {q.peek()}")
    print(f"Удален элемент: {q.dequeue()}")
    print(f"Очередь после удаления: {q}")
    print(f"Очередь пуста? {q.is_empty()}")


def demo_task_processing():
    print("\nДемонстрация обработки задач:")
    tasks = [("Задача 1", 3), ("Задача 2", 2), ("Задача 3", 5), ("Задача 4", 1)]
    process_tasks(tasks)


def demo_merge_sort():
    print("\nДемонстрация сортировки слиянием:")
    arr = [38, 27, 43, 3, 9, 82, 10]
    print(f"Исходный массив: {arr}")
    merge_sort(arr)
    print(f"Отсортированный массив: {arr}")


if __name__ == "__main__":
    demo_queue()
    demo_task_processing()
    demo_merge_sort()

    # Тестирование производительности
    print("\nТестирование производительности сортировок:")
    test_sorting_algorithms()