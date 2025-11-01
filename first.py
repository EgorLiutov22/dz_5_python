import threading


def squares():
    print("Поток квадратов запущен")
    for i in range(1, 11):
        print(f"Квадрат числа {i} = {i**2}")
    print("Поток квадратов остановлен")


def cubes():
    print("Поток кубов запущен")
    for i in range(1, 11):
        print(f"Куб числа {i} = {i**3}")
    print("Поток кубов остановлен")


square_thread = threading.Thread(target=squares)
cube_thread = threading.Thread(target=cubes)

square_thread.start()
cube_thread.start()

square_thread.join()
cube_thread.join()

print("Все потоки завершили работу")
