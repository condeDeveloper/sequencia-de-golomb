"""Os casos de minuto, rodados uma vez no job das tabelas.

    pytest -m pesado
"""

import pytest

from golomb import juiz
from golomb.medidas import confere_trocas, golomb, ondas, trocas_de_sinal

pytestmark = pytest.mark.pesado


def test_caminhada_ate_10_a_12():
    g = golomb()
    assert juiz.caminhada(10 ** 12, g.a) == g(10 ** 12) == 31347587


def test_tres_ondas_ate_10_a_12():
    t = trocas_de_sinal(10 ** 12)
    o = ondas(t)
    assert len(o) == 3
    assert o[:2] == [(2, 75868, 2428), (5056897, 7685276, 9731)]
    assert o[2][2] == 26931
    assert len(t) == 39090
    assert confere_trocas(t) == 0
