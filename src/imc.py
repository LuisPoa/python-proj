# Calcula o IMC

try:
    peso = float(input("Insira o peso em kg: "))
    altura = float(input("Insira a altura em metros: "))
except ValueError:
    print("Insira apenas números, se tiver casas decimais utilize o separador '.'")

imc = peso / (altura ** 2)
print(f"O IMC é {imc}")