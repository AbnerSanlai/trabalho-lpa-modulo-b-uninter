# ===== Constantes do Layout =====
WIDTH = 64
TITLE = f"Bem-vindo a Loja de Marmitas do Abner Sanlai Probio Carvalho"
MENU_TEXT = "Cardápio"
ONION_STEAK = "Bife Acebolado"
CHICKEN_STEAK = "Filé de Frango"
BA_VALUE_P = 16.00
BA_VALUE_M = 18.00
BA_VALUE_G = 22.00
FF_VALUE_P = 15.00
FF_VALUE_M = 17.00
FF_VALUE_G = 21.00


# ================================
##Metodo que mostra o Titulo do Sistema
def view_menu():
    print("-" * WIDTH)
    print(f"{'-' * ((WIDTH - len(TITLE)) // 2)}{TITLE}{'-' * ((WIDTH - len(TITLE)) // 2)}")
    print("-" * WIDTH)
    print(f"{'-' * ((WIDTH - len(MENU_TEXT)) // 2)}{MENU_TEXT}{'-' * ((WIDTH - len(MENU_TEXT)) // 2)}")
    print("-" * WIDTH)
    print(f"---| {'Tamanho':^8} | {'Bife Acebolado (BA)':^20} | {'Filé de Frango (FF)':^20} |---")
    print(f"---| {'P':^8} | {'R$ 16.00':^20} | {'R$ 15.00':^20} |---")
    print(f"---| {'M':^8} | {'R$ 18.00':^20} | {'R$ 17.00':^20} |---")
    print(f"---| {'G':^8} | {'R$ 22.00':^20} | {'R$ 21.00':^20} |---")
    print("-" * WIDTH)

### Metodo que pega o input do do sabor ###
def read_lunchbox_flavor():
    while True:
        input_user = input("Entre com o sabor desejado(BA/FF): ")

        if input_user.lower() != "ba" and input_user.lower() != "ff":
            print("Sabor Inválido. tente novamente\n")
            continue
        else:
            return input_user




### Metodo que pega o input do Tamanho e adicionar  o valor total ###
def read_lunchbox_size(value_total: float,lunchbox_flavor: str ):
    while True:
        input_user = input("Entre com o tamanho desejado (P/M/G): ").strip().upper()

        ## Validação dos tamanhos
        if input_user.lower() == "p":
            if lunchbox_flavor.lower() == "ba":
                return value_total + BA_VALUE_P, f"Você pediu um {ONION_STEAK} no tamanho {input_user.upper()}: R$ {BA_VALUE_P:.2f}"
            return value_total + FF_VALUE_P, f"Você pediu um {CHICKEN_STEAK} no tamanho {input_user.upper()}: R$ {FF_VALUE_P:.2f}"
        elif input_user.lower() == "m":
            if lunchbox_flavor.lower() == "ba":
                return value_total + BA_VALUE_M, f"Você pediu um {ONION_STEAK} no tamanho {input_user.upper()}: R$ {BA_VALUE_M:.2f}"
            return value_total + FF_VALUE_M, f"Você pediu um {CHICKEN_STEAK} no tamanho {input_user.upper()}: R$ {FF_VALUE_M:.2f}"
        elif input_user.lower() == "g":
            if lunchbox_flavor.lower() == "ba":
                return value_total + BA_VALUE_G, f"Você pediu um {ONION_STEAK} no tamanho {input_user.upper()}: R$ {BA_VALUE_G:.2f}"
            return value_total + FF_VALUE_G, f"Você pediu um {CHICKEN_STEAK} no tamanho {input_user.upper()}: R$ {FF_VALUE_G:.2f}"
        else:
            print("Tamanho inválido. Tente Novamente\n")
            return value_total,""





#Menu
view_menu()

value_total = 0
##Variavel para sair do loop
exit = False
while not exit:
   ## Lé a entrada do sabor da  marmita
   lunchbox_flavor = read_lunchbox_flavor()
   ## Le o tamanho da marmita e retorna ja o valor total e a mensagem final para o usuario
   value_total,msg = read_lunchbox_size(value_total,lunchbox_flavor)

   if msg != '':
       ##printa a mensagem  para o usuario do pedido
       print(msg)
       print("\n")
       ## Loop para validar se  o usuario quer fazer mais pedidos
       while True:
           exitProgram = input("Deseja mais alguma coisa (S/N)?").strip().lower()
           if exitProgram == "s":
               break  # sai  do loop que valida se o usuario que fazer mais pedidos
           elif exitProgram == "n":
               #print o  valor total do pedido
               print(f"O Valor total a ser pago é R$ {value_total:.2f}")
               exit = True  # encerra o while principal
               break
           else:
               print("Opção inválida! Digite S ou N.")
               continue











