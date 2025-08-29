# ===== Config =====
WIDTH = 60
id_global = 5511527
lista_funcionarios = []


# Função que centraliza o texto com traços
def center_with_dashes(text: str, width: int) -> str:
    if not text:
        return "-" * width
    text = f" {text} "
    left  = (width - len(text)) // 2
    right = width - len(text) - left
    return "-" * left + text + "-" * right

# Função que gera um ID único para cada funcionário
def gerar_id():
    global id_global
    id_global += 1
    return id_global

# Função que cadastra um novo funcionário
def cadastrar_funcionario(id):
    print(f'Id do Funcionário: {id}')
    nome = input("Por favor  entre  com o nome do funcionário: ")
    setor = input("Por favor entre com o setor do funcionário: ")
    # Validação do salário
    while True:
        try:
            salario = float(input("Por favor entre com o salário do funcionário: "))
        except ValueError:
            print("Salário inválido. Por favor entre com um valor numérico.")
            continue
        break
    # Criando o dicionário do funcionário e adicionando à lista
    funcionario = {
        "id": id,
        "nome": nome,
        "setor": setor,
        "salario": salario
    }
    lista_funcionarios.append(funcionario)
    print(f"Funcionário {nome} cadastrado com sucesso!")

# Função que consulta funcionários por ID ou setor
def consultar_funcionario(id,setor):
    # Consulta por ID
    if id is not None:
        for funcionario in lista_funcionarios:
            if funcionario["id"] == id:
                print(f"ID: {funcionario['id']}\nNome: {funcionario['nome']}\nSetor: {funcionario['setor']}\nSalário: R$ {funcionario['salario']:.2f}\n")
                return
        print(f"Nenhum funcionário encontrado com ID {id}.")
    # Consulta por setor
    elif setor is not None:
        encontrados = [f for f in lista_funcionarios if f["setor"].lower() == setor.lower()]
        if encontrados:
            for funcionario in encontrados:
                print(f"ID: {funcionario['id']}\nNome: {funcionario['nome']}\nSetor: {funcionario['setor']}\nSalário: R$ {funcionario['salario']:.2f}\n")
        else:
            print(f"Nenhum funcionário encontrado no setor {setor}.")
    # Consulta todos os funcionários
    else :
        if lista_funcionarios:
            for funcionario in lista_funcionarios:
                print(f"ID: {funcionario['id']}\nNome: {funcionario['nome']}\nSetor: {funcionario['setor']}\nSalário: R$ {funcionario['salario']:.2f}\n")
        else:
            print("Nenhum funcionário cadastrado.")


# Função que remove um funcionário por ID
def remover_funcionario():
    while True:
        try:
            id = int(input("digite o id do funcionário a ser removido ou 0 para sair: "))
            # Sai se o usuário digitar 0
            if id == 0:
                print("Operação de remoção cancelada.")
                return
            # Procura e remove o funcionário
            for i, funcionario in enumerate(lista_funcionarios):
                if funcionario["id"] == id:
                    del lista_funcionarios[i]
                    print(f"Funcionário  removido com sucesso!")
                    return
            print(f"Nenhum funcionário encontrado com ID {id}.")
        except ValueError:
            print("ID inválido. Por favor entre com um valor numérico.")


print(f"Bem vindo a Empresa do Abner Sanlai Probio Carvalho")
# Loop principal do menu
view_main_menu = True
view_register_menu = False
while True:
   # Mostrando o menu principal
    if view_main_menu:
        print(center_with_dashes("", WIDTH))
        print(center_with_dashes("MENU PRINCIPAL", WIDTH))
        print("Escolha a opção desejada:")
        print("1 - Cadastrar Funcionários")
        print("2 - Consultar Funcionário(s)")
        print("3 - Remover Funcionário")
        print("4 - Encerrar Programa")
        choice = input(">> ")
        # Processando a escolha do usuário
        if choice == "1":
            view_main_menu = False
            print(center_with_dashes("", WIDTH))
            print(center_with_dashes("CADASTRO DE FUNCIONÁRIOS", WIDTH))
            cadastrar_funcionario(gerar_id())
            view_main_menu = True

        elif choice == "2":
            # Consulta de funcionários
            while True:
                view_main_menu = False
                print(center_with_dashes("", WIDTH))
                print(center_with_dashes("CONSULTA DE FUNCIONÁRIOS", WIDTH))
                print("Escolha a opção desejada:")
                print("1 - Consultar todos os funcionários")
                print("2 - Consultar funcionário por id")
                print("3 - Consultar funcionário(s) por setor")
                print("4 - Retornar")
                choice = input(">> ")

                if choice == "1":
                    consultar_funcionario(None,None)
                elif choice == "2":
                 while True:
                    try:
                        id = int(input("digite o id do funcionário: "))
                        consultar_funcionario(id,None)
                        break
                    except ValueError:
                        print("ID inválido. Por favor entre com um valor numérico.")
                elif choice == "3":
                    setor = input("digite o setor do funcionário: ")
                    consultar_funcionario(None,setor)
                elif choice == "4":
                    view_main_menu = True
                    break
                else:
                    print("Opção inválida. Tente novamente.")
        # Remoção de funcionário
        elif choice == "3":
            view_main_menu = False
            if not lista_funcionarios:
                print("Nenhum funcionário cadastrado para  remover.")
                view_main_menu = True
                continue
            else:
                while True:
                    print(center_with_dashes("", WIDTH))
                    print(center_with_dashes("Remover Funcionário", WIDTH))
                    remover_funcionario()
                    break
                view_main_menu = True
        elif choice == "4":
            break
        else:
         print("Digite uma opção válida.")

