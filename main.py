
def bubble_sort(numbers: list[float], ascending: bool = True) -> list[float]:
    n = len(numbers)
    for i in range(n - 1):
        for j in range(n - i - 1):
            # Меняем местами в зависимости от направления сортировки
            if (ascending and numbers[j] > numbers[j + 1]) or (not ascending and numbers[j] < numbers[j + 1]):
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers


def main():
    n = int(input("Введите количество чисел n: "))
    if n <= 0:
        print("Количество чисел должно быть положительным!")
        return

    numbers = []
    for i in range(n):
        num = float(input(f"Введите число №{i + 1}: "))
        numbers.append(num)

    print("\nИсходный список:", numbers)

    direction = input("Введите направление сортировки ('возрастание' или 'убывание'): ").strip().lower()
    if direction in ("возрастание", "по возрастанию", "asc", "a"):
        ascending = True
    elif direction in ("убывание", "по убыванию", "desc", "d"):
        ascending = False
    else:
        print("Некорректный ввод направления сортировки! Используется сортировка по возрастанию.")
        ascending = True

    sorted_numbers = bubble_sort(numbers, ascending)
    print("\nОтсортированный список:", sorted_numbers)


if __name__ == "__main__":
    main()
