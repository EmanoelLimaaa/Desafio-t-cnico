import json

# Dados do estoque em JSON
dados_estoque = """
{
	"estoque":
	[
	  {
		"codigoProduto": 101,
		"descricaoProduto": "Caneta Azul",
		"estoque": 150
	  },
	  {
		"codigoProduto": 102,
		"descricaoProduto": "Caderno Universitário",
		"estoque": 75
	  },
	  {
		"codigoProduto": 103,
		"descricaoProduto": "Borracha Branca",
		"estoque": 200
	  },
	  {
		"codigoProduto": 104,
		"descricaoProduto": "Lápis Preto HB",
		"estoque": 320
	  },
	  {
		"codigoProduto": 105,
		"descricaoProduto": "Marcador de Texto Amarelo",
		"estoque": 90
	  }
	]
}
"""

# Carregar os dados
data = json.loads(dados_estoque)
estoque = data["estoque"]

# Dicionário para facilitar acesso por código
estoque_dict = {item["codigoProduto"]: item for item in estoque}

# Simular algumas movimentações
movimentacoes = [
    {"id": 1, "codigoProduto": 101, "tipo": "entrada", "quantidade": 50, "descricao": "Compra de fornecedor"},
    {"id": 2, "codigoProduto": 102, "tipo": "saida", "quantidade": 10, "descricao": "Venda para cliente"},
    {"id": 3, "codigoProduto": 103, "tipo": "entrada", "quantidade": 20, "descricao": "Devolução"},
    {"id": 4, "codigoProduto": 104, "tipo": "saida", "quantidade": 5, "descricao": "Uso interno"},
    {"id": 5, "codigoProduto": 105, "tipo": "entrada", "quantidade": 15, "descricao": "Reabastecimento"}
]

# Processar movimentações
for mov in movimentacoes:
    cod = mov["codigoProduto"]
    if cod in estoque_dict:
        if mov["tipo"] == "entrada":
            estoque_dict[cod]["estoque"] += mov["quantidade"]
        elif mov["tipo"] == "saida":
            estoque_dict[cod]["estoque"] -= mov["quantidade"]
        print(f"Movimentação ID {mov['id']}: {mov['descricao']} - Produto {cod} ({estoque_dict[cod]['descricaoProduto']}) - Estoque final: {estoque_dict[cod]['estoque']}")

# Imprimir estoque final
print("\nEstoque final:")
for item in estoque:
    print(f"{item['codigoProduto']} - {item['descricaoProduto']}: {item['estoque']}")
