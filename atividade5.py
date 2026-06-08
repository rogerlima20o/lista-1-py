venda = [250, 330, 440, 540, 350, 250, 368, 40, 250, 30, 30]
vendedores = ['maria', 'mara', 'joão', 'silva', 'santos', 'mario', 'carlos', 'marly', 'xuxa', 'chica', 'zinha']
meta = 50
i = 0

print("Vendedores que bateram a meta:")
print("-" * 30)

while i < len(vendedores):
    if venda[i] >= meta:
        print(vendedores[i])
    i += 1