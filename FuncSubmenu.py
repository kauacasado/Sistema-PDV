import FuncCadastro

def submenu_cadastros():
    opcao = -1

    while opcao != 0:
        print("-----Cadastros-----")
        print("1 - Listar produtos")
        print("2 - Listar clientes")
        print("3 - Listar vendedores")
        print("0 - Voltar ao menu principal")

        opcao = int(input("Digite sua opção: "))

        if opcao == 1:
            FuncCadastro.listarprodutos()
        elif opcao == 2:
            FuncCadastro.listarclientes()
        elif opcao == 3:
            FuncCadastro.listarvendedores()
        elif opcao == 0:
            print("Voltando ao menu principal...")
        else:
            print("Opção inválida!")