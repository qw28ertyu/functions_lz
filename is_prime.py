def is_prime(chislo):  # простое ли число
    if chislo < 1:
        return False  # числа 1 и меньше не будут простыми
    for i in range(2, chislo // 2 + 1):
        if chislo % i == 0:
            return False  # если есть делится - число составное

    return True  # если нет делителей - число простое

def main():
    chislo = int(input("введите целое число: "))

    if is_prime(chislo):
        print("число простое")  # выводится, если число простое
    else:
        print("число составное")  # выводится, если число составное

if __name__ == "__main__":
    main()
