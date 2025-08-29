
print("Bem-vindo á Loja do Abner Sanlai Probio Carvalho")

# Função que pega  a  quantidade de parcelas passada  pelo usuario e faz as  validações necessarias
def read_installments():
    while True:
        input_user = input("Insira a quantidade  de parcelas: ")
        try:
            installment = int(input_user)
            if installment <= 0:
                raise ValueError
            return int(installment)
        except ValueError:
            print(f"Número de parcelas inválido: '{input_user}'.")

# Função  que pega o valor do pedido passado pelo  usuario e faz as validações necessarias
def  read_order_value():
    while True:
        intput_user = input("Insira o valor do valor do pedido: ")
        try:
            order_value = float(intput_user)
            if order_value <= 0:
                raise ValueError
            return float(order_value)
        except ValueError:
            print(f"Valor informando não e valido: '{intput_user}'.")


valorDoPedido  = read_order_value()
quantidadeParcelas =  read_installments()



# Função  que valida a quantidade de parcelas e  aplica  o  juros.
def calculate_installments(order_value, installments):
    if installments < 4:
        return order_value
    elif installments >= 4 and installments < 6:
        return order_value * 1.04
    elif installments >= 6 and installments < 9:
        return order_value * 1.08
    elif installments >= 9 and installments < 13:
        return order_value * 1.16
    else:
        return order_value * 1.32

valor_total =  calculate_installments(valorDoPedido, quantidadeParcelas)
valor_parcela = valor_total / quantidadeParcelas


print(f"O Valor das  parcelas é de: $ {valor_parcela:.2f}")
print(f"O Valor total Parcelado é de: $ {valor_total:.2f}")



