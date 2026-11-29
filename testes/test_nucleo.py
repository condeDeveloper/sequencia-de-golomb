"""A definicao, os blocos e os casos que se conferem de cabeca."""

import pytest

from golomb.nucleo import Golomb, gerar


@pytest.fixture(scope='module')
def g():
    return Golomb(10 ** 4)


def test_comeco_da_sequencia():
    assert gerar(15)[1:] == [1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 6]


def test_cada_valor_aparece_a_de_v_vezes():
    a = gerar(10 ** 5)
    conta = {}
    for x in a[1:]:
        conta[x] = conta.get(x, 0) + 1
    ultimo = a[-1]
    for v, q in conta.items():
        if v < ultimo:  # o ultimo valor pode estar cortado no fim da lista
            assert q == a[v]


def test_nunca_desce():
    a = gerar(10 ** 5)
    assert all(a[i] <= a[i + 1] for i in range(1, len(a) - 1))


def test_blocos_contra_a_lista(g):
    a = gerar(2 * 10 ** 6)
    for n in range(10 ** 4 + 1, 2 * 10 ** 6, 101):
        assert g(n) == a[n]


def test_ultimo_indice_contra_a_lista(g):
    a = gerar(2 * 10 ** 6)
    ultimo = {}
    for i, x in enumerate(a):
        ultimo[x] = i
    for v in range(1, a[-1]):
        assert g.ultimo_indice(v) == ultimo[v]


def test_alcance(g):
    with pytest.raises(ValueError):
        g(g.alcance + 1)
    assert g(g.alcance) > 0


def test_indice_zero_nao_existe(g):
    with pytest.raises(ValueError):
        g(0)
