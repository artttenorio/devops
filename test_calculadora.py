import pytest

from calculadora import calcular_total, obter_desconto_do_cupom


def test_total_sem_desconto():
    itens = [(10.0, 2), (5.0, 1)]

    assert calcular_total(itens) == 25.0


def test_total_com_dez_por_cento_de_desconto():
    itens = [(100.0, 2), (50.0, 1)]

    assert calcular_total(itens, desconto_percentual=10) == 225.0


def test_desconto_invalido():
    with pytest.raises(ValueError):
        calcular_total([(100.0, 1)], desconto_percentual=110)

def test_desconto_cupom_devops():
    desconto = obter_desconto_do_cupom("CUPOMDEVOPS10")

    assert calcular_total(
        [(100.0, 1)],
        desconto_percentual=desconto
    ) == 90.0

def test_cupom_invalido():
    with pytest.raises(ValueError):
        obter_desconto_do_cupom("invalido")

def test_desconto_promocao_e_cupom():
    desconto_promocao = 5
    desconto_cupom = obter_desconto_do_cupom("CUPOMDEVOPS10")

    desconto_total = desconto_promocao + desconto_cupom

    total = calcular_total(
        [(100.0, 1)],
        desconto_percentual=desconto_total
    )

    assert total == 85.0