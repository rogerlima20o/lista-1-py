import random

numero_secreto = random.randint(1, 100)
palpite = 0 
tentativas = 0

print("Jogo de Adivinhação - Versão Iniciante")
print("Escolhi um número entre 1 e 100. Tente adivinhar!")
print("-" * 30)

while palpite != numero_secreto:
    palpite = int(input("Digite o seu palpite: "))
    tentativas += 1
    
    if palpite < numero_secreto:
        print("Dica: O número secreto é MAIOR.")
    elif palpite > numero_secreto:
        print("Dica: O número secreto é MENOR.")

print("-" * 30)
print(f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativa(s)!")