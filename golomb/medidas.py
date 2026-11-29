"""As tabelas do README.

A assintota e a de Fine (1980): a(n) ~ phi^(2 - phi) * n^(phi - 1), com phi a
razao de ouro. As contas com ela vao em Decimal de 50 algarismos, menos a
varredura de trocas de sinal, que usa float para andar, cai para Decimal
quando a diferenca fica abaixo de 10^-6, e refaz em Decimal cada troca que
acha.
"""

from decimal import Decimal, getcontext

from .nucleo import Golomb

getcontext().prec = 50
PHI = (1 + Decimal(5).sqrt()) / 2
K = PHI ** (2 - PHI)
E = PHI - 1

_G = None


def golomb():
    global _G
    if _G is None:
        _G = Golomb()
    return _G


def assintota(n):
    return K * Decimal(n) ** E


def potencias(kmax=15):
    """[(k, a(10^k), assintota, erro relativo)]."""
    g = golomb()
    out = []
    for k in range(1, kmax + 1):
        n = 10 ** k
        x = g(n)
        y = assintota(n)
        out.append((k, x, y, (x - y) / y))
    return out


def _positivo(v, n, kf, ef):
    """v - assintota(n) > 0, em float; perto de zero, refeito em Decimal.

    Em n ~ 2 * 10^11 o float da conta erra por uns 2 * 10^-8, e ha corridas em
    que a diferenca verdadeira e da ordem de 10^-9. Abaixo de 10^-6 a conta vai
    para o Decimal de 50 algarismos.
    """
    d = v - kf * n ** ef
    if -1e-6 < d < 1e-6:
        return v - assintota(n) > 0
    return d > 0


def trocas_de_sinal(nmax):
    """Os n <= nmax em que o sinal de a(n) - assintota(n) muda.

    a(n) e constante numa corrida e a assintota sobe, entao dentro de uma
    corrida o erro so desce: troca no maximo uma vez, e pode voltar a trocar
    no salto para a corrida seguinte. Basta olhar o primeiro e o ultimo n de
    cada corrida. Devolve o primeiro n com o sinal novo.
    """
    g = golomb()
    a = g.a
    kf = float(K)
    ef = float(E)
    w = 1
    fim = 1
    r = 0
    v = 0
    sinal = None
    achados = []
    while r < nmax:
        v += 1
        if v > fim:
            w += 1
            fim += a[w]
        esq = r + 1
        r += w
        if sinal is not None and _positivo(v, esq, kf, ef) != sinal:
            achados.append(esq)
            sinal = not sinal
        if r > nmax:
            break
        s_dir = _positivo(v, r, kf, ef)
        if s_dir != sinal:
            if sinal is not None:
                # a troca foi dentro da corrida: acha o primeiro n por bissecao
                lo, hi = esq, r
                while lo < hi:
                    mid = (lo + hi) // 2
                    if _positivo(v, mid, kf, ef) == s_dir:
                        hi = mid
                    else:
                        lo = mid + 1
                achados.append(lo)
            sinal = s_dir
    return achados


def confere_trocas(trocas):
    """Refaz em Decimal o sinal antes e depois de cada troca achada em float."""
    g = golomb()
    ruins = 0
    for n in trocas:
        antes = g(n - 1) - assintota(n - 1) > 0
        depois = g(n) - assintota(n) > 0
        if antes == depois:
            ruins += 1
    return ruins


def ondas(trocas):
    """Agrupa as trocas em ondas: trocas separadas por menos de um fator 2."""
    grupos = []
    for n in trocas:
        if grupos and n < 2 * grupos[-1][-1]:
            grupos[-1].append(n)
        else:
            grupos.append([n])
    return [(gr[0], gr[-1], len(gr)) for gr in grupos]


def pior_erro(kmax=15, por_decada=100):
    """O maior |a(n) - assintota| / n^(phi-1) numa grade de n, de 10^3 em diante."""
    g = golomb()
    melhor = (Decimal(0), 0)
    for i in range(3 * por_decada, kmax * por_decada + 1):
        n = int(Decimal(10) ** (Decimal(i) / por_decada))
        e = abs(g(n) - assintota(n)) / Decimal(n) ** E
        if e > melhor[0]:
            melhor = (e, n)
    return melhor

