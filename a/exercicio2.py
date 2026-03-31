def calcular_total(quantidade, preco_unitario):
     total = quantidade * preco_unitario
     return total

valor_da_venda = calcular_total(3,5.50)
print(f"O valor a pagar é:R${valor_da_venda}")

valor_da_venda = calcular_total(3,5/50)
print(f"O valor a pagar é:R${valor_da_venda}")

valor_da_venda = calcular_total(3,5+50)
print(f"O valor a pagar é:R${valor_da_venda}")

valor_da_venda = calcular_total(3,5*50)
print(f"O valor a pagar é:R${valor_da_venda}")

valor_da_venda = calcular_total(3,5-50)
print(f"O valor a pagar é:R${valor_da_venda}")