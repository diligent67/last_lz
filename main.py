import life_zone
import pyramid
def main():
    # предоставляем пользователю выбор, какую задачу запустить
    print("Выберите задачу для запуска:")
    print("1 — life_zone")
    print("2 — pyramid")
    choice = input("Введите номер: ")
    if choice == "1":
        print("Задача 1:")
        life_zone.main()
    elif choice == "2":
        print("Задача 2:")
        pyramid.main()
    else:
        print("Неверный выбор")
# точка входа при запуске главного файла
if __name__ == "__main__":
    main()
