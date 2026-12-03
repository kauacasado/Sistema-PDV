# Sistema PDV

Sistema de Ponto de Venda (PDV) desenvolvido em Python como projeto acadêmico em grupo.

## Objetivo

Desenvolver um sistema para auxiliar no gerenciamento de produtos, clientes, vendedores, vendas e controle financeiro de um estabelecimento comercial.

## Funcionalidades

- [x] Cadastro de produtos (código, nome, valor e estoque)
- [x] Listagem de produtos
- [x] Cadastro de clientes
- [x] Listagem de clientes
- [x] Cadastro de vendedores
- [x] Listagem de vendedores
- [x] Realização de vendas vinculadas a clientes e vendedores
- [x] Carrinho com múltiplos produtos
- [x] Verificação de disponibilidade em estoque
- [x] Atualização automática do estoque após a venda
- [x] Emissão de recibo com data, vendedor, produtos e valores individuais
- [x] Cálculo de comissão de 5% por venda
- [x] Cálculo de imposto de 25% sobre as vendas
- [x] Relatório de produtos vendidos
- [x] Relatório financeiro de vendas, impostos e comissões por vendedor

## Tecnologias utilizadas

- Python
- Visual Studio Code
- Git e GitHub

## Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/kauacasado/Sistema-PDV.git
   ```

2. Entre na pasta do projeto:
   ```bash
   cd Sistema-PDV
   ```

3. Execute o sistema:
   ```bash
   python MenuPrincipal.py
   ```

## Organização dos arquivos

- `MenuPrincipal.py` — Menu principal do sistema.
- `DadosDoSistema.py` — Armazenamento dos dados em listas.
- `FuncCadastro.py` — Cadastro e listagem de produtos, clientes e vendedores.
- `FuncSubmenu.py` — Menu de consulta dos cadastros.
- `FuncVendas.py` — Processo de vendas, carrinho, recibo e controle de estoque.
- `FuncFinanceiras.py` — Relatórios financeiros.

## Status do projeto

Concluído — Projeto acadêmico funcional desenvolvido em Python.

## Desenvolvedores

Projeto acadêmico desenvolvido em grupo.