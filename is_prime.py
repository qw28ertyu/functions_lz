def is_prime(chislo):  # простое ли число
    if chislo < 2:
        return False  # числа 1 и меньше не будут простыми
    for i in range(2, chislo // 2 + 1):
        if chislo % i == 0:
            return False  # если есть делится - число составное

    return True  # если нет делителей - число простое

def main():
    chislo = int(input("введите целое число: "))

    if chislo < 0:
        print("отрицательное число не является ни простым, ни составным")
        return

    if chislo in (0, 1):
        print("число не является ни простым, ни составным")
        return
        
    if is_prime(chislo):
        print("число простое")  # выводится, если число простое
    else:
        print("число составное")  # выводится, если число составное

if __name__ == "__main__":
    main()
