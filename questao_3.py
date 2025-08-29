## Constantes do Layout =====
MODEL_TSHIRT_TEXT = "Entre com o modelo desejado \nMCS - Manga Curta Simples \nMLS - Manga Longa Simples \nMCE - Manga Curta Com Estampa \nMLE - Manga Longa Com Estampa \n"
FRETE_TEXT = "Escolha o time de Frete: \n1 - Frete por transportadora - R$ 100.00 \n2 - Frete por Sedex - R$ 200.00 \n0 - Retirar pedido na fabrica - R$ 0.00 \n"
MCS_VALUE = 1.80
MLS_VALUE = 2.10
MCE_VALUE = 2.90
MLE_VALUE = 3.20
discount_5 = 0.05
discount_7 = 0.07
discount_12 = 0.12

PRICE_MAP = {
    "mcs": MCS_VALUE,
    "mls": MLS_VALUE,
    "mce": MCE_VALUE,
    "mle": MLE_VALUE,
}

## Metodo que pega o input do do modelo da camiseta ###
def escolha_modelo():
    # Mostrando as opções de modelos
    print(MODEL_TSHIRT_TEXT)
    while True:
        # Pegando o input do usuario e normalizando para minusculo e tirando espaços
        user_input = input(">> ").strip().lower()

        try:
            # Validando o input do usuario
            if user_input != "mcs" and user_input != "mls" and user_input != "mce" and user_input != "mle":
               print("Escolha inválida,Entre com o modelo novamente.")
               # Mostrando as opções de modelos
               print(MODEL_TSHIRT_TEXT)
               # Forçando o usuario a entrar com um valor valido novamente pelo raise
               raise ValueError
            return user_input.upper(), PRICE_MAP[user_input]
        except ValueError:
            print("")


## Metodo que pega o input do do numero de camisetas ###
def num_camisetas():
    while True:
        # Pegando o input do usuario
        user_input = input("Entre com  o numero de  Camisetas:")
        # Validando o input do usuario
        try:
          qtd_tshirt = int(user_input)
          if qtd_tshirt <= 0:
              print("O Pedido deve ser maior que 0")
              raise ValueError
          elif 20 <= qtd_tshirt < 200:
              value_discount = discount_5
          elif 200 <= qtd_tshirt < 2000:
              value_discount = discount_7
          elif 2000 <= qtd_tshirt <= 20000:
              value_discount = discount_12
          elif qtd_tshirt > 20000:
              print("Não aceitamos tantas camisetas de uma vez")
              # Forçando o usuario a entrar com um valor valido novamente pelo raise
              raise ValueError
          else:
              value_discount = 0.0
          # retorna o valor do desconto e a quantidade de camisetas
          return value_discount, qtd_tshirt
        except ValueError:
            print("Porfavor, entre com  o numero de  Camisetas novamente")

## Metodo que pega o input do do frete ###
def frete():
    # Mostrando as opções de frete
    print(FRETE_TEXT)
    while True:
        try:
            user_input = int(input(">> "))
            if user_input != 1 and user_input != 2 and user_input != 0:
                raise ValueError
            if user_input == 1:
                return 100.00
            elif user_input == 2:
                return 200.00
            else:
                return 0.00
        except ValueError:
            print("Escolha inválida")
            print(FRETE_TEXT)


## Inicio do Programa
print("Bem vindo a fabrica de camisetas do Abner Sanlai Probio Carvalho")

# Pegando o modelo da camiseta
tshirt_model,value_unit_tshirt = escolha_modelo()
# Pegando o numero de camisetas e o desconto
discount,qtd_tshirt = num_camisetas()
# Pegando o valor do frete
shipping_rate = frete()
# Calculando o valor total
value_tshirt = value_unit_tshirt * qtd_tshirt;
# Calculando o valor do desconto
value_discount = value_tshirt * discount
# Calculando o valor total com desconto e frete
value_total = (value_tshirt - value_discount) + shipping_rate
# Calculando a quantidade de camisetas com desconto
qtd_com_desc = int(qtd_tshirt * (1 - discount))
# Mostrando o resumo do pedido
print(
    f"Total: R$ {value_total:.2f} "
    f"({tshirt_model}: R$ {value_unit_tshirt:.2f} * "
    f"Quantidade (com desconto): {qtd_com_desc} "
    f"+ frete: {shipping_rate:.2f})"
)
