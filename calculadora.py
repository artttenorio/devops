CUPONS_PERTENCUAIS = {
"CUPOMDEVOPS10": 10,
"BOASVINDAS": 5,
}

def obter_desconto_do_cupom(cupom):
    if cupom is None:
        return 0

    codigo = cupom.strip().upper()
    if codigo not in CUPONS_PERTENCUAIS:
        raise ValueError("Cupom promocional invalido.")

    return CUPONS_PERTENCUAIS[codigo]

def ler_cupom_devops():
    codigo_cupom = input("Digite o cupom de desconto (deixe em branco se nao tiver): ")
    return codigo_cupom == "CUPOMDEVOPS10"


def calcular_total(itens, desconto_percentual=0, cupom_devops=False):
    """
    Calcula o total de uma compra.

    Cada item representa uma tupla no formato:
    (preco_unitario, quantidade)
    """

    if not 0 <= desconto_percentual <= 100:
        raise ValueError("O desconto total precisa estar entre 0 e 100.")

    subtotal = sum(
        preco_unitario * quantidade
        for preco_unitario, quantidade in itens
    )

    total = subtotal - (subtotal * desconto_percentual / 100)

    return round(total, 2)


if __name__ == "__main__":
    itens = [
        (100, 1),
    ]

    desconto_promocao = float(
        input("Digite o desconto da promoção (%): ")
    )

    codigo_cupom = input(
        "Digite o cupom de desconto (deixe em branco se nao tiver): "
    )

    desconto_cupom = obter_desconto_do_cupom(
        codigo_cupom if codigo_cupom else None
    )

    desconto_total = desconto_promocao + desconto_cupom

    total = calcular_total(
        itens,
        desconto_percentual=desconto_total
    )

    print(f"Total: {total}")
