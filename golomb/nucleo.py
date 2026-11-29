"""A sequencia de Golomb e o termo de indice 10^15 sem gerar os anteriores.

a(n) e quantas vezes o numero n aparece na sequencia, com a(1) = 1, e a
sequencia nao desce:

    1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 6, ...

O 1 aparece uma vez, o 2 duas, o 3 duas (porque a(3) = 2), o 4 tres...

Gerar a lista direto pela definicao custa um passo por termo. Para chegar
em n = 10^15 isso nao serve. O truque e subir dois niveis:

- b(v) = a(1) + ... + a(v) e o ultimo indice onde aparece o valor v.
  Entao a(N) e o menor v com b(v) >= N.
- b(v) cresce em degraus: para os v de um mesmo bloco, a(v) vale o mesmo w, e
  b sobe w por passo. O bloco de w tem a(w) elementos. Com
  C(w) = 1*a(1) + 2*a(2) + ... + w*a(w), o b no fim do bloco de w e C(w).

Achar a(N) vira: achar o bloco w com C(w-1) < N <= C(w), e dentro dele andar
de w em w. Uma lista de um milhao de termos alcanca N ate uns 2,3 * 10^15.
"""

from bisect import bisect_left


def gerar(m):
    """a(0..m) pela definicao: o valor v entra a(v) vezes. a(0) = 0 e enfeite."""
    a = [0, 1, 2, 2]
    v = 3
    while len(a) <= m:
        a.extend([v] * a[v])
        v += 1
    return a[:m + 1]


class Golomb:
    """a(N) para N grande, a partir de uma lista de m termos."""

    def __init__(self, m=10 ** 6):
        a = gerar(m)
        b = [0] * (m + 1)
        c = [0] * (m + 1)
        for w in range(1, m + 1):
            b[w] = b[w - 1] + a[w]
            c[w] = c[w - 1] + w * a[w]
        self.m = m
        self.a = a
        self.b = b
        self.c = c

    @property
    def alcance(self):
        """O maior N que esta lista responde."""
        return self.c[self.m]

    def __call__(self, n):
        if n < 1:
            raise ValueError('a sequencia comeca em 1')
        if n <= self.m:
            return self.a[n]
        if n > self.alcance:
            raise ValueError('%d passa do alcance %d; use uma lista maior' % (n, self.alcance))
        w = bisect_left(self.c, n)          # c[w-1] < n <= c[w]
        # os v do bloco de w comecam em b[w-1] + 1, e b(v) sobe w por passo
        return self.b[w - 1] + -(-(n - self.c[w - 1]) // w)

    def ultimo_indice(self, v):
        """b(v): o ultimo n com a(n) = v (A001463)."""
        if v <= self.m:
            return self.b[v]
        w = self(v)
        # os v' do bloco de w antes de v somam w cada
        return self.c[w - 1] + w * (v - self.b[w - 1])
