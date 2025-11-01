import threading
import time


def print_numbers(thread_name, delay=1):
    print(f"Поток '{thread_name}' запущен")

    for i in range(1, 11):
        print(f"Поток '{thread_name}': {i}")
        time.sleep(delay)

    print(f"Поток '{thread_name}' закончен")


threads = []
num_threads = 3

for i in range(num_threads):
    thread = threading.Thread(target=print_numbers, args=(f"Поток-{i + 1}",))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Все потоки завершили работу")
