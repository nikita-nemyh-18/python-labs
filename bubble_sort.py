import random
from time import perf_counter


def bubble_sort(a):
    a = a.copy()
    comparisons = swaps = 0
    for end in range(len(a) - 1, 0, -1):
        for i in range(end):
            comparisons += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swaps += 1
    return a, comparisons, swaps


def bubble_flag(a):
    a = a.copy()
    comparisons = swaps = 0
    for end in range(len(a) - 1, 0, -1):
        changed = False
        for i in range(end):
            comparisons += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swaps += 1
                changed = True
        if not changed:
            break
    return a, comparisons, swaps


def bubble_border(a):
    a = a.copy()
    comparisons = swaps = 0
    end = len(a) - 1
    while end > 0:
        last = 0
        for i in range(end):
            comparisons += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swaps += 1
                last = i
        end = last
    return a, comparisons, swaps


def make_data():
    random.seed(42)
    base = [random.randint(0, 9999) for _ in range(5000)]
    duplicates = [random.randint(0, 49) for _ in range(5000)]
    nearly = sorted(base)
    for _ in range(50):
        i = random.randint(0, len(nearly) - 2)
        nearly[i], nearly[i + 1] = nearly[i + 1], nearly[i]

    return {
        "A_random": base,
        "B_sorted": sorted(base),
        "C_reverse": sorted(base, reverse=True),
        "D_nearly": nearly,
        "E_dups": duplicates
    }


def main():
    data = make_data()
    n = len(data["A_random"])
    print("Ожидается сравнений у базовой версии:", n * (n - 1) // 2)

    for sort in (bubble_sort, bubble_flag, bubble_border):
        print("\n" + sort.__name__)
        print("Набор       Сравнения    Обмены   Время, с   Проверка")
        for name, numbers in data.items():
            start = perf_counter()
            result, comparisons, swaps = sort(numbers)
            seconds = perf_counter() - start
            correct = result == sorted(numbers)
            print(f"{name:10} {comparisons:10} {swaps:9} {seconds:10.5f}   {correct}")


if __name__ == "__main__":
    main()
