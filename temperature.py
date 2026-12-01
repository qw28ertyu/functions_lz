def temperature (C): #перевод температуры из градусов Цельсия в градусы по Фаренгейту
    return (C * 9 / 5) + 32
def main():
    C = int(input("введите температуру в градусах Цельсия:  "))
    print(f"{C}°C")
    F = temperature (C)
    print(f"{C}°C = температура в градусах по Фаренгейту {F:.1f}°F")

if __name__ == "__main__":
    main()
