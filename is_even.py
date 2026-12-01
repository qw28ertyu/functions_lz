def is_even (chislo):
    return (chislo % 2)==0  #чётное ли число

def main():
    chislo = int(input("введите целое число: "))

    if is_even(chislo):
        print("число четное")  #выводится, если число чётное 
    else:
        print("число нечетное")  #выводится, если число нечётное 

if __name__ == "__main__":
    main()


