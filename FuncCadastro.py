import DadosDoSistema

def cadastrarproduto():
    codigo_produto = int(input("Insira o código do produto: "))
    nome_produto = input("Insira o nome do produto: ")
    valor_produto = float(input("Insira o valor do produto: "))
    estoque_produto = int(input("Insira quantos desse produto estão em estoque: "))

    for item in DadosDoSistema.produtos:
        if item["codigo"] == codigo_produto:
            print("Esse produto já está cadastrado")
            return
        
    produto = {
    "codigo": codigo_produto,
    "nome": nome_produto,
    "valor": valor_produto,
    "estoque": estoque_produto,
}
    DadosDoSistema.produtos.append(produto)
    print("O produto foi cadastrado no sistema!")

def listarprodutos():
    for itens in DadosDoSistema.produtos:
        print("Código:", itens["codigo"])
        print("Nome:", itens["nome"])
        print("Valor:", itens["valor"])
        print("Estoque:", itens["estoque"])

def cadastrarcliente():
    codigo_cliente = int(input("Insira o código do cliente: "))
    nome_cliente = input("Insira o nome do cliente: ")

    for item in DadosDoSistema.clientes:
        if item["codigo"] == codigo_cliente:
            print("Este cliente já está cadastrado!")
            return

    cliente = {
        "codigo": codigo_cliente,
        "nome": nome_cliente,
    }
    DadosDoSistema.clientes.append(cliente)
    print("O cliente foi cadastrado no sistema!")

def listarclientes():
    for itens in DadosDoSistema.clientes:
        print("Código:", itens["codigo"])
        print("Nome:", itens["nome"])

def cadastrarvendedores():
    codigo_vendedor = int(input("Insira o código do vendedor: "))
    nome_vendedor = input("Insira o nome do vendedor: ")

    for item in DadosDoSistema.vendedores:
        if item["codigo"] == codigo_vendedor:
            print("Este vendedor já está cadastrado!")
            return

    vendedor = {
        "codigo": codigo_vendedor,
        "nome": nome_vendedor,
    }
    DadosDoSistema.vendedores.append(vendedor)
    print("O vendedor foi cadastrado no sistema!")

def listarvendedores():
    for itens in DadosDoSistema.vendedores:
        print("Código:", itens["codigo"])
        print("Nome:", itens["nome"])