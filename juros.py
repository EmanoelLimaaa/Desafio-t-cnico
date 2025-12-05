from datetime import datetime

# Função para calcular juros
def calcular_juros(valor, data_vencimento_str):
    # Converter a string da data para objeto datetime
    data_vencimento = datetime.strptime(data_vencimento_str, "%Y-%m-%d")
    data_hoje = datetime.now()

    # Calcular dias de atraso
    dias_atraso = (data_hoje - data_vencimento).days

    if dias_atraso > 0:
        juros = valor * dias_atraso * 0.025  # 2,5% ao dia
        return juros
    else:
        return 0  # Sem atraso, sem juros

# Exemplo de uso
if __name__ == "__main__":
    valor = 1000.00
    data_vencimento = "2023-10-01"  # Exemplo de data de vencimento
    juros_calculados = calcular_juros(valor, data_vencimento)
    print(f"Valor: R$ {valor:.2f}")
    print(f"Data de vencimento: {data_vencimento}")
    print(f"Juros calculados: R$ {juros_calculados:.2f}")
