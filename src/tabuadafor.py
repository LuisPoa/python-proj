# Calcula a tabuada do número informado

try:
    num = int(input("Insira um número inteiro para cálculo da tabuada: "))
    for n in range(1, 11):
        print(f"{num} x {n} = {num * n}")
        
except ValueError:
    print("Insira um número inteiro!")
    