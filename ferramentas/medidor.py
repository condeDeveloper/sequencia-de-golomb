"""Medidor: as tabelas do README, conferidas contra o juiz.

    python ferramentas/medidor.py          trocas de sinal ate 10^9, caminhada ate 10^10
    python ferramentas/medidor.py --tudo   trocas ate 10^12, caminhada ate 10^12 (uns 2 min)

Sai com codigo 1 se alguma conferencia NAO BATE.
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from golomb import juiz  # noqa: E402
from golomb.medidas import confere_trocas, golomb, ondas, pior_erro, potencias, trocas_de_sinal  # noqa: E402
from golomb.nucleo import gerar  # noqa: E402

FALHAS = []


def confere(nome, ok):
    print('- %s: %s' % (nome, 'bate' if ok else 'NAO BATE'))
    if not ok:
        FALHAS.append(nome)


def main():
    tudo = '--tudo' in sys.argv
    kcam = 12 if tudo else 10
    ntrocas = 10 ** 12 if tudo else 10 ** 9
    t0 = time.time()
    g = golomb()

    print('## Conferencias')
    print()
    a = gerar(10 ** 7)
    confere('definicao contra Mallows ate 10^7', a == juiz.mallows(10 ** 7))
    confere('10.000 termos contra A001462', juiz.impressao(a[1:10001]) == juiz.A001462)
    confere('10.000 ultimos indices contra A001463',
            juiz.impressao([g.ultimo_indice(v) for v in range(1, 10001)]) == juiz.A001463)
    confere('blocos contra a lista de 10^7 (de 10^6 + 1 a 10^7, de 997 em 997)',
            all(g(n) == a[n] for n in range(10 ** 6 + 1, 10 ** 7 + 1, 997)))
    confere('blocos contra a caminhada em 10^k, k = 1..%d' % kcam,
            all(g(10 ** k) == juiz.caminhada(10 ** k, g.a) for k in range(1, kcam + 1)))

    print()
    print('## a(10^k) contra a assintota de Fine')
    print()
    print('| k | a(10^k) | phi^(2-phi) * n^(phi-1) | erro relativo |')
    print('|---|---|---|---|')
    for k, x, y, r in potencias():
        print('| %d | %s | %s | %+.3e |' % (k, format(x, ','), format(round(y, 3), ','), r))

    print()
    print('## Trocas de sinal do erro ate %s' % format(ntrocas, ','))
    print()
    t = trocas_de_sinal(ntrocas)
    confere('cada troca refeita em Decimal', confere_trocas(t) == 0)
    print()
    print('| onda | primeira troca | ultima troca | trocas |')
    print('|---|---|---|---|')
    for i, (ini, fim, q) in enumerate(ondas(t), start=1):
        print('| %d | %s | %s | %s |' % (i, format(ini, ','), format(fim, ','), format(q, ',')))
    print()
    print('total: %s trocas' % format(len(t), ','))

    print()
    e, n = pior_erro()
    print('Maior |a(n) - assintota| / n^(phi-1) na grade de 10^3 a 10^15: %.6f, em n = %d' % (e, n))
    print('Alcance da lista de 10^6 termos: %s' % format(g.alcance, ','))

    print()
    print('(%.1f s)' % (time.time() - t0))
    if FALHAS:
        print('NAO BATE: %s' % ', '.join(FALHAS))
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
