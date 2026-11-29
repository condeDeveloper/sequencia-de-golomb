"""Linha de comando.

    python -m golomb                  a(10^k) de k = 1 a 15, contra a assintota
    python -m golomb 1000000000000    um termo
    python -m golomb trocas 10000000  onde o erro troca de sinal
"""

import sys

from .medidas import golomb, ondas, potencias, trocas_de_sinal


def main():
    args = sys.argv[1:]
    if args and args[0].isdigit():
        n = int(args[0])
        print('a(%d) = %d' % (n, golomb()(n)))
        return 0
    if args and args[0] == 'trocas':
        nmax = int(args[1]) if len(args) > 1 else 10 ** 7
        t = trocas_de_sinal(nmax)
        print('%d trocas de sinal ate %d' % (len(t), nmax))
        for ini, fim, q in ondas(t):
            print('   de %d a %d: %d trocas' % (ini, fim, q))
        return 0
    for k, x, y, r in potencias():
        print('a(10^%-2d) = %-13d assintota %.3f  erro relativo %+.3e' % (k, x, y, r))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
