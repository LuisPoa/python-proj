# Verifica se um número é multiplo de 3 e imprime Fizz, se o número for múltiplo de 5 imprime Buzz, se for múltiplo dos dois, imprime os dois

def fizzbuzz(n: int):
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

def main():
    try:
        n = int(input("Digite o valor de N (>= 1): ").strip())
        if n < 1:
            raise ValueError("N deve ser >= 1.")
        fizzbuzz(n)
    except ValueError as e:
        print("Entrada inválida:", e)

if __name__ == "__main__":
    main()

    