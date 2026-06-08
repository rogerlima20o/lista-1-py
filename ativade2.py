meta = 10000
vendas = [
    ['João', 15000],
    ['Julia', 27000],
    ['Marcus', 9900],
    ['Maria', 3750],
    ['Ana', 10300],
    ['Alon', 7870],
]

print("Relatório de Metas Batidas:")
print("-" * 30)

for item in vendas:
    nome = item[0]
    valor_venda = item[1]
    if valor_venda >= meta:
        print(f"O(A) vendedor(a) {nome} bateu a meta! Vendeu: R$ {valor_venda}")

print("-" * 30)