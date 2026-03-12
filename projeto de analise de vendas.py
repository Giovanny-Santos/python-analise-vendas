vendas = {'Produto A': 300, 'Produto B': 80, 'Produto C': 60,
 'Produto D': 200, 'Produto E': 250, 'Produto F': 30}
total = 0
total = int(total)
mais_vendido = 0
for i in vendas:
    total += vendas[i]
    print(i, vendas[i])
    if mais_vendido < vendas[i]:
        mais_vendido = vendas[i]

print(mais_vendido)
print(total)