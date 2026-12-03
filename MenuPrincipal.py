import FuncCadastro
import FuncVendas
import FuncSubmenu
import FuncFinanceiras

opcao = ""

while opcao != "0":
    print("-----Bem vindo ao PDV-----")
    print("-----escolha uma opção-----")
    print("1 - Cadastrar produto")
    print("2 - Cadastrar cliente")
    print("3 - Cadastrar vendedor")
    print("4 - Consultar Cadastros")
    print("5 - realizar venda")
    print("6 - Consultar relatórios de venda")
    print("0 - Sair")
    opcao = input("Digite sua opção de escolha: ")
    if opcao == "1":
        FuncCadastro.cadastrarproduto()
    elif opcao == "2":
        FuncCadastro.cadastrarcliente()
    elif opcao == "3":
        FuncCadastro.cadastrarvendedores()
    elif opcao == "4":
        FuncSubmenu.submenu_cadastros()
    elif opcao == "5":
        FuncVendas.realizarvenda()
    elif opcao == "6":
        FuncFinanceiras.relatorio_financeiro()
    elif opcao == "0":
        print("SISTEMA ENCERRADO")
    else:
        print("Opção inválida! Tente novamente.")