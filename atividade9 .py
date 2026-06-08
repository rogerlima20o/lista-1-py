numero = int(input("Digite um número para ver a tabuada: "))
contador = 1

print(f"\nTabuada do {numero}:")
print("-" * 15)

while contador <= 10:
    resultado = numero * contador
    print(f"{numero} x {contador} = {resultado}")
    contador += 1

print("-" * 15)
print("Fim da tabuada!")