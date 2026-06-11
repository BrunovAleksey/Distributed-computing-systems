import threading
import keyboard
import time
import random

'''
def worker_thread(thread_id, event):
    """
    Функция для рабочего потока, который ожидает событие
    """
    print(f"Поток {thread_id} запущен и ожидает событие")

    # Ожидаем установку события
    event.wait()

    print(f"Поток {thread_id} продолжил работу")

    # Имитируем работу
    time.sleep(1)
    print(f"Поток {thread_id} завершил работу")


def controller_thread(event, cycles=3):
    """
    Функция для управляющего потока
    """
    for i in range(cycles):
        print(f"\n--- Цикл {i + 1} ---")

        # Ждем случайное время (1-5 секунд)
        wait_time = random.uniform(1, 5)
        print(f"Управляющий поток ждет {wait_time:.2f} секунд...")
        time.sleep(wait_time)

        # Устанавливаем событие
        print("Управляющий поток: УСТАНОВКА события!")
        event.set()

        # Даем время рабочим потокам выполниться
        time.sleep(3)

    print("\nУправляющий поток завершил работу")


def main():
    # Создаем событие
    event = threading.Event()

    # Количество рабочих потоков
    num_workers = 4

    # Создаем и запускаем рабочие потоки
    workers = []
    for i in range(num_workers):
        worker = threading.Thread(target=worker_thread, args=(i, event))
        #worker.daemon = True  # Потоки завершатся при завершении main
        workers.append(worker)
        worker.start()

    # Даем время потокам запуститься и начать ожидание
    time.sleep(1)

    # Запускаем управляющий поток
    controller = threading.Thread(target=controller_thread, args=(event, 3))
    controller.start()

    # Ждем завершения управляющего потока
    controller.join()

    print("\nПрограмма завершена")


if __name__ == "__main__":
    main()'''

def worker_thread(thread_id, event, stop_event, cycles):

    n = 0
    while not stop_event.is_set():
        print(f"Поток {thread_id} в цикле {n+1} запущен и ожидает событие")

        # Ожидаем установку события
        event.wait()

        print(f"Поток {thread_id} продолжил работу")

        # Имитируем работу
        time.sleep(2)
        print(f"Поток {thread_id} завершил работу")
        n += 1
        time.sleep(1)


def controller_thread(event, stop_event, interval=3, cycles=3):

    for i in range(cycles):
        print(f"\n--- Цикл {i + 1} ---")
        # Ждем случайное время (1-5 секунд)
        wait_time = random.uniform(1, 5)
        print(f"Управляющий поток ждет {wait_time:.2f} секунд...")
        time.sleep(wait_time)

        # Устанавливаем событие
        print("Управляющий поток: УСТАНОВКА события!")
        event.set()

        # Даем время рабочим потокам выполниться
        time.sleep(2)

        # Сбрасываем событие
        print("Управляющий поток: СБРОС события!")
        event.clear()

        # Ждем перед следующим циклом
        time.sleep(interval)

    print("\nУправляющий поток завершил работу")
    stop_event.set()



def main():
    event = threading.Event()
    stop_event = threading.Event()

    num_workers = 5
    cycles = 3

    workers = []
    for i in range(num_workers):
        worker = threading.Thread(target=worker_thread, args=(i, event, stop_event, cycles))
        worker.daemon = True  # Потоки завершатся при завершении main
        workers.append(worker)
        worker.start()

    # Даем время потокам запуститься и начать ожидание
    time.sleep(1)

    # Запускаем управляющий поток
    controller = threading.Thread(target=controller_thread, args=(event, stop_event, 3, cycles))
    controller.start()

    # Ждем завершения управляющего потока
    controller.join()

    '''key = keyboard.read_event()
    if key.event_type == keyboard.KEY_DOWN:
        controller_thread_key(event, key)'''

    print("\nПрограмма завершена")


if __name__ == "__main__":
    main()
