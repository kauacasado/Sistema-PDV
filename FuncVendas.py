import DadosDoSistema
from datetime import datetime

def realizarvenda():
    cliente_escolhido = 0

    print("----Qual cliente está comprando?----")

    for cliente in DadosDoSistema.clientes:
        print("Código:", cliente["codigo"])
        print("Nome:", cliente["nome"])
        
    codigo_cliente = int(input("Digite o código do cliente: "))

    codigo_encontrado = 0

    for cliente in DadosDoSistema.clientes:
        if codigo_cliente == cliente["codigo"]:
            codigo_encontrado = 1
            cliente_escolhido = cliente

    if codigo_encontrado == 0:
        print("Código inexistente!")
        return

    if cliente_escolhido != 0:
        print("Cliente de código:", cliente_escolhido["codigo"], "e nome:", cliente_escolhido["nome"], "escolhido!")

        vendedor_escolhido = 0

        print("-----Qual vendedor está realizando a venda?-----")

        for vendedor in DadosDoSistema.vendedores:
            print("Código:", vendedor["codigo"])
            print("Nome", vendedor["nome"])

        codigo_vendedor = int(input("Digite o código do vendedor: "))

        codigo_encontrado = 0

        for vendedor in DadosDoSistema.vendedores:
            if codigo_vendedor == vendedor["codigo"]:
                codigo_encontrado = 1
                vendedor_escolhido = vendedor

        if codigo_encontrado == 0:
             print("Código inexistente!")
             return

        if vendedor_escolhido != 0:
            print("Vendedor de código:", vendedor_escolhido["codigo"], "e nome:", vendedor_escolhido["nome"], "escolhido!")

            produto_escolhido = 0
            print("-----Escolha o seu produto e adicione ao carrinho-----")

            carrinho =[]
            continuar = "s"
            while continuar == "s":

                for produto in DadosDoSistema.produtos:
                    print("Código:", produto["codigo"])
                    print("Nome:", produto["nome"])
                    print("Valor:", produto["valor"])
                    print("Estoque:", produto["estoque"])

                codigo_produto = int(input("Digite o código do produto que deseja adicionar: "))

                codigo_encontrado = 0

                for produto in DadosDoSistema.produtos:
                    if codigo_produto == produto["codigo"]:
                        codigo_encontrado = 1
                        produto_escolhido = produto

                if codigo_encontrado == 0:
                    print("Código inexistente!")
                    return

                if produto_escolhido != 0:
                    print("Produto de código:", produto_escolhido["codigo"], "e nome:", produto_escolhido["nome"], "escolhido!")

                    quantidade = int(input("Insira a quantidade do produto desejado: "))

                    if quantidade <= 0:
                        print("Quantidade inválida!")
                        continue

                    quantidade_no_carrinho = 0

                    for item in carrinho:
                        if item["produto"]["codigo"] == produto_escolhido["codigo"]:
                            quantidade_no_carrinho += item["quantidade"]

                    if quantidade + quantidade_no_carrinho > produto_escolhido["estoque"]:
                        print("Quantidade indisponivel em estoque!")
                    else:
                        print("Quantidade disponivel em estoque!")

                        item_carrinho = {
                            "produto": produto_escolhido,
                            "quantidade": quantidade,
                            "subtotal": produto_escolhido["valor"] * quantidade
                        }
                        carrinho.append(item_carrinho)
                        print(carrinho)

                continuar = input("Deseja continuar adicionando produtos? s/n: ").lower()
                if continuar == "n":
                    if len(carrinho) == 0:
                        print("Não é possivel finalizar uma venda sem produtos!")
                        return
                    
                    print("Venda finalizada!")

                    total_venda = 0
                    
                    for item in carrinho:
                        total_venda = item["subtotal"] + total_venda
                                        
                    print("Total da venda: R$",total_venda)

                    comissao = total_venda * 0.05
                    imposto = total_venda * 0.25
                    data_venda = datetime.now().strftime("%d/%m/%Y")

                    venda_realizada = {
                        "cliente": cliente_escolhido,
                        "vendedor": vendedor_escolhido,
                        "produtos": carrinho,
                        "total": total_venda,
                        "comissao": comissao,
                        "imposto": imposto,
                        "data": data_venda,
                    }
                    DadosDoSistema.vendas.append(venda_realizada)

                    for item in carrinho:
                        produto = item["produto"]
                        produto["estoque"] = produto["estoque"] - item["quantidade"]

                elif continuar != "s":
                    print("Opção inválida, escolha entre s ou n.")
                    continuar = "s"

            print("=======RECIBO DE VENDA=======")

            print("Data:", venda_realizada["data"])
            print("Cliente:", venda_realizada["cliente"]["nome"])
            print("Vendedor:", venda_realizada["vendedor"]["nome"])

            print("-------PRODUTOS-------")
            for item in venda_realizada["produtos"]:
                produto = item["produto"]

                print("Produto:", produto["nome"])
                print("Quantidade:", item["quantidade"])
                print("Valor unitário: R$", produto["valor"])
                print("Subtotal: R$", item["subtotal"])
                print("-----------------------------")

            print("TOTAL DE VENDA: R$", venda_realizada["total"])
            print("==============================")