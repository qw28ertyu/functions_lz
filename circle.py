import math 

def area (radius): #вычисление площади круга 
    return math.pi * radius ** 2

def length(radius): #вычисление длины окружности
    return 2 * math.pi * radius 

def main():
    radius = float(input("введите радиус круга: "))
    S = area(radius)
    C = length(radius)
    print(f"площадь вашего круга: {S:.2f}")
    print(f"длина окружности: {C:.2f}")

if __name__ == "__main__":
    main()