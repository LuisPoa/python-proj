# Realiza a conversão da temperatura de Celsius para Fahrenheit

try:
    tempCelsius = input("Escreva qual a temperatura em Celsius que tu quer converter para Fahrenhait: ")
    temp = float(tempCelsius)
    tempFah = (temp * (9 / 5)) + 32
except ValueError:
    print("Forneça um valor para temperatura utilizando apenas números, caso tenha decimais, separar com '.'")
print(f"A temperatura de {temp}º Celsius é de {tempFah}º Fahrenheit. ")