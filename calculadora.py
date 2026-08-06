CUPOM_DEVOPS_PERCENTUAL = 5

def calcular_total(itens, desconto_percentual=0, cupom_devops=False):
    """
    Calcula o total de uma compra.

    Cada item representa uma tupla no formato:
    (preco_unitario, quantidade)
    """
    if not 0 <= desconto_percentual <= 100:
        raise ValueError("O desconto precisa estar entre 0 e 100.")

    if cupom_devops:
        desconto_percentual += CUPOM_DEVOPS_PERCENTUAL

    if not 0 <= desconto_percentual <= 100:
        raise ValueError("O desconto total precisa estar entre 0 e 100.")

    subtotal = sum(
        preco_unitario * quantidade
        for preco_unitario, quantidade in itens
    )

    total = subtotal - (subtotal * desconto_percentual / 100)

    return round(total, 2)
