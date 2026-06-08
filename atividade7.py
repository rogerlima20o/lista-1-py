palavra = input("Digite uma palavra: ").lower()
vogais = "aeiou"
contador_vogais = 0
indice = 0

while indice < len(palavra):
    letra_atual = palavra[indice]
    if letra_atual in vogais:
        contador_vogais += 1
    indice += 1

print("-" * 30)
print(f"A palavra '{palavra}' tem {contador_vogais} vogais.")