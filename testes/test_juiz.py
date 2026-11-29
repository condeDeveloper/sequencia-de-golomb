"""O juiz contra a OEIS, e o nucleo contra o juiz."""

from golomb import juiz
from golomb.nucleo import Golomb, gerar


def test_mallows_e_a_definicao_ate_um_milhao():
    assert juiz.mallows(10 ** 6) == gerar(10 ** 6)


def test_a001462():
    assert juiz.impressao(gerar(10000)[1:]) == juiz.A001462


def test_a001463():
    g = Golomb(10 ** 5)
    assert juiz.impressao([g.ultimo_indice(v) for v in range(1, 10001)]) == juiz.A001463


def test_caminhada_contra_os_blocos_ate_10_a_10():
    g = Golomb()
    for k in range(1, 11):
        assert juiz.caminhada(10 ** k, g.a) == g(10 ** k)


def test_caminhada_em_numeros_quebrados():
    g = Golomb()
    for n in (7, 999, 123456789, 9876543210):
        assert juiz.caminhada(n, g.a) == g(n)
