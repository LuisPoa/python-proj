#Faz calculos simples

try:
    print("Aplicação para calculos simples")
    x = float(input("Escreva o 1º número: "))
    op = input("selecione o operador (+, -, * ou /): ")
    y = float(input("Escreva o 2º número: "))

    if op == '+':
        res = x + y
    elif op == '-':
        res = x - y
    elif op == '*':
        res = x * y
    else:
        res = x / y
except ValueError:
    print("Escreva números ou os operadores quando solicitado e conforme orientação, para números com casas decimais utilize '.'")

print(f"O resultado da operação {x} {op} {y} é {res}.")
