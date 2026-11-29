"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from golomb.medidas import confere_trocas, golomb, ondas, potencias, trocas_de_sinal


def test_a_de_10_a_15():
    assert golomb()(10 ** 15) == 2240208500


def test_potencias_de_dez():
    assert [x for _, x, _, _ in potencias()] == [
        5, 21, 86, 356, 1479, 6137, 25474, 105729, 438744, 1820598,
        7554625, 31347587, 130080604, 539816163, 2240208500]


def test_sinais_do_erro_nas_potencias():
    sinais = ''.join('+' if r > 0 else '-' for _, _, _, r in potencias())
    assert sinais == '+++---+++++----'


def test_erro_relativo_em_10_a_15():
    k, x, y, r = potencias()[-1]
    assert round(float(r), 7) == -0.0001095


def test_duas_ondas_ate_um_bilhao():
    t = trocas_de_sinal(10 ** 9)
    assert len(t) == 12159
    assert ondas(t) == [(2, 75868, 2428), (5056897, 7685276, 9731)]
    assert confere_trocas(t) == 0


def test_alcance_da_lista_de_um_milhao():
    assert golomb().alcance == 2344023456102415
