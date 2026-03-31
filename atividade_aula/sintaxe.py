def descrever_pedido(tamanho, tipo_grao):
     print (f"Preparando um café {tamanho} com graos do tipo {tipo_grao}")
descrever_pedido ("Grande", "Arábica")


def calcular_total(tamanho, tipo_grao):
     total = tamanho * tipo_grao
     return total
valor_da_venda = calcular_total(3,5.50)
print(f"O valor a pagar seu café é:R${valor_da_venda}")