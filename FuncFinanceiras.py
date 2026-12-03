import DadosDoSistema

def relatorio_financeiro():

    total_vendas = 0

    for venda in DadosDoSistema.vendas:
        total_vendas += venda["total"]

    total_comissoes = 0
    total_impostos = 0

    for venda in DadosDoSistema.vendas:
       total_comissoes += venda["comissao"]
       total_impostos += venda["imposto"]

    print("Total arrecadado em vendas:", total_vendas)
    print("total de comissões:", total_comissoes)
    print("total de impostos:", total_impostos)

    quantidade_de_vendas = len(DadosDoSistema.vendas)
    print("Quantidade de vendas realizadas:", quantidade_de_vendas)

    print("\n-----PRODUTOS VENDIDOS-----")

    produtos_vendidos = []

    for venda in DadosDoSistema.vendas:
        for item in venda["produtos"]:

            produto = item["produto"]
            quantidade = item["quantidade"]

            produto_encontrado = 0

            for registro in produtos_vendidos:
                if registro["codigo"] == produto["codigo"]:
                    registro["quantidade"] += quantidade
                    produto_encontrado = 1

            if produto_encontrado == 0:
                produtos_vendidos.append({
                    "codigo": produto["codigo"],
                    "nome": produto["nome"],
                    "quantidade": quantidade
                })

    for produto in produtos_vendidos:
        print("Produto:", produto["nome"])
        print("Quantidade vendida:", produto["quantidade"])

    print("-----RELATÓRIO DE VENDEDORES----")

    relatorio_vendedores = []

    for venda in DadosDoSistema.vendas:

        vendedor = venda["vendedor"]
        vendedor_encontrado = 0

        for registro in relatorio_vendedores:
            if registro["codigo"] == vendedor["codigo"]:
                registro["quantidade_de_vendas"] += 1
                registro["total_vendido"] += venda["total"]
                registro["comissao"] += venda["comissao"]
                vendedor_encontrado = 1

        if vendedor_encontrado == 0:
            relatorio_vendedores.append({
                "codigo": vendedor["codigo"],
                "nome": vendedor["nome"],
                "quantidade_de_vendas": 1,
                "total_vendido": venda["total"],
                "comissao": venda["comissao"],
            })

    for vendedor in relatorio_vendedores:
        print("Vendedor:", vendedor["nome"])
        print("Vendas realizadas:", vendedor["quantidade_de_vendas"])
        print("Total vendido:", vendedor["total_vendido"])
        print("Comissão acumulada:", vendedor["comissao"])