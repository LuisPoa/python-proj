# Realiza soma a partir de inputs
try:
    a = input("1º Número: ")
    b = input("2º Número: ")
    c = int(a) + int(b)
except ValueError:
    print("Pro favor, digite um número inteiro válido")
print(f"A soma de {a} com {b} é {c}!" )