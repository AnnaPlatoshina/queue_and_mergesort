class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Добавляет элемент в очередь"""
        self.items.append(item)

    def dequeue(self):
        """Удаляет и возвращает первый элемент очереди"""
        if not self.is_empty():
            return self.items.pop(0)
        raise IndexError("Очередь пуста")

    def is_empty(self):
        """Проверяет, пуста ли очередь"""
        return len(self.items) == 0

    def peek(self):
        """Возвращает первый элемент очереди без удаления"""
        if not self.is_empty():
            return self.items[0]
        raise IndexError("Очередь пуста")

    def size(self):
        """Возвращает размер очереди"""
        return len(self.items)

    def __str__(self):
        return str(self.items)


def process_tasks(tasks):
    """
    Обрабатывает задачи из очереди и выводит время завершения каждой задачи
    :param tasks: список кортежей (имя_задачи, время_выполнения)
    """
    task_queue = Queue()
    current_time = 0

    # Добавляем все задачи в очередь
    for task in tasks:
        task_queue.enqueue(task)

    print("Начало обработки задач:")
    while not task_queue.is_empty():
        task_name, duration = task_queue.dequeue()
        print(f"Задача '{task_name}' начата в {current_time}")
        current_time += duration
        print(f"Задача '{task_name}' завершена в {current_time}")

    print("\nВсе задачи завершены!")