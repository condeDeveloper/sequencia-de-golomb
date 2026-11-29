"""O juiz: tres caminhos que nao passam pela formula dos blocos.

1. A recorrencia de Mallows, a(n) = 1 + a(n - a(a(n - 1))), que nao fala em
   contar repeticoes.
2. A caminhada: anda valor por valor somando, sem C nem busca binaria. Custa
   um passo por valor de a(N), entao chega a 10^12 (uns 31 milhoes de passos)
   mas nao a 10^15.
3. Os b-files da OEIS em impressao digital: A001462 (a sequencia) e A001463
   (os ultimos indices), 10.000 termos cada.
"""

MOD = (1 << 61) - 1

A001462 = (10000, 2203359, 402095095159160874)
A001463 = (10000, 8418338927, 1817218497721014663)


def impressao(valores):
    h = 0
    s = 0
    n = 0
    for x in valores:
        h = (h * 1000003 + x) % MOD
        s = (s + x) % MOD
        n += 1
    return n, s, h


def mallows(m):
    a = [0, 1]
    for n in range(2, m + 1):
        a.append(1 + a[n - a[a[n - 1]]])
    return a


def caminhada(n, a):
    """a(n) andando valor por valor.

    v percorre 1, 2, 3...; w = a(v) e o valor do bloco em que v esta, e sobe
    quando v passa do fim do bloco (o fim anda a(w) por bloco). s = b(v) soma
    w a cada passo. Para no primeiro v com s >= n.

    `a` e uma lista curta da sequencia, so para ler a(w): w chega a a(a(n)),
    que e 51.619 para n = 10^12.
    """
    w = 1
    fim = 1
    s = 0
    v = 0
    while True:
        v += 1
        if v > fim:
            w += 1
            fim += a[w]
        s += w
        if s >= n:
            return v
