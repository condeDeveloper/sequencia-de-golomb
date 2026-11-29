# sequencia-de-golomb

A sequência de Golomb em Python 3.10+, sem dependência nenhuma. O termo de índice
10^15 sai em menos de um segundo, sem gerar os anteriores, e três juízes que não usam a
mesma conta conferem o resultado.

## A sequência

`a(n)` é quantas vezes o número `n` aparece na própria sequência, com `a(1) = 1` e sem
nunca descer:

```
1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, ...
```

O 1 aparece uma vez, o 2 duas, o 3 duas (porque `a(3) = 2`), o 4 três, e assim por
diante. Fine provou em 1980 que `a(n)` cresce como `phi^(2 - phi) * n^(phi - 1)`, com
`phi` a razão de ouro.

## Os quatro achados

- **`a(10^15) = 2.240.208.500`, a partir de uma lista de um milhão de termos.** A
  assíntota de Fine dá 2.240.453.871, um erro relativo de -1,1 × 10^-4. A lista de um
  milhão de termos alcança qualquer índice até 2.344.023.456.102.415.
- **O erro da assíntota troca de sinal em ondas.** Até 10^12 são 39.090 trocas, em três
  ondas separadas por longos trechos sem nenhuma troca. A primeira onda tem 2.428 trocas,
  de 2 a 75.868. A segunda tem 9.731, de 5.056.897 a 7.685.276. A terceira tem 26.931,
  de 194.197.490.939 a 194.569.241.708. Entre uma onda e outra o sinal não muda nenhuma
  vez.
- **Nas potências de 10 o sinal faz `+++---+++++----`.** `a(10^k)` fica acima da
  assíntota de 10 a 10^3, abaixo de 10^4 a 10^6, acima de 10^7 a 10^11 e abaixo de 10^12
  a 10^15.
- **Três caminhos independentes dão o mesmo número.** São a fórmula dos blocos, a
  recorrência de Mallows (até 10^7) e a caminhada valor por valor (em 10^k, até 10^12).
  Os 10.000 primeiros termos batem com A001462 e os 10.000 primeiros últimos índices com
  A001463.

## Como chega a 10^15

Seja `b(v) = a(1) + ... + a(v)`, o último índice onde aparece o valor `v`. Então `a(N)`
é o menor `v` com `b(v) >= N`.

O `b` sobe em degraus. Para os `v` de um mesmo bloco, `a(v)` vale o mesmo `w`, e `b`
sobe `w` por passo. O bloco de `w` tem `a(w)` elementos, e no fim dele `b` vale
`C(w) = 1·a(1) + 2·a(2) + ... + w·a(w)`. Achar `a(N)` vira duas contas:

1. achar, por busca binária, o bloco `w` com `C(w - 1) < N <= C(w)`;
2. dentro dele, andar de `w` em `w`: `a(N) = b(w - 1) + teto((N - C(w - 1)) / w)`.

Com `a`, `b` e `C` de um milhão de termos (que se montam em menos de um segundo), `C` passa de
2,3 × 10^15.

## Os três juízes

- **A recorrência de Mallows**, `a(n) = 1 + a(n - a(a(n - 1)))`. Ela não fala em contar
  repetições e bate com a definição em todos os termos até 10^7.
- **A caminhada.** Anda valor por valor somando `b(v)`, sem `C` e sem busca binária. Custa
  um passo por valor de `a(N)`, então chega a 10^12 (31.347.587 passos), mas não a
  10^15.
- **A OEIS em impressão digital**: número de termos, soma e hash polinomial dos b-files
  de A001462 e A001463.

## a(10^k) contra a assíntota

| k | a(10^k) | phi^(2-phi) · n^(phi-1) | erro relativo |
|---|---|---|---|
| 1 | 5 | 4,987 | +2,559e-03 |
| 2 | 21 | 20,696 | +1,467e-02 |
| 3 | 86 | 85,887 | +1,314e-03 |
| 4 | 356 | 356,420 | -1,179e-03 |
| 5 | 1.479 | 1.479,095 | -6,434e-05 |
| 6 | 6.137 | 6.138,046 | -1,703e-04 |
| 7 | 25.474 | 25.472,062 | +7,610e-05 |
| 8 | 105.729 | 105.705,622 | +2,212e-04 |
| 9 | 438.744 | 438.664,080 | +1,822e-04 |
| 10 | 1.820.598 | 1.820.396,798 | +1,105e-04 |
| 11 | 7.554.625 | 7.554.401,303 | +2,961e-05 |
| 12 | 31.347.587 | 31.349.747,002 | -6,890e-05 |
| 13 | 130.080.604 | 130.097.223,809 | -1,277e-04 |
| 14 | 539.816.163 | 539.885.940,444 | -1,292e-04 |
| 15 | 2.240.208.500 | 2.240.453.871,003 | -1,095e-04 |

Numa grade de 100 pontos por década, de 10^3 a 10^15, o maior `|erro| / n^(phi-1)` é
0,005974, em `n = 1148`.

## Como acha as trocas de sinal

Numa corrida `a(n)` é constante e a assíntota sobe, então dentro dela o erro só desce:
troca de sinal no máximo uma vez, e pode voltar a trocar no salto para a corrida
seguinte. Basta olhar a ponta de cada corrida e, quando o sinal muda no meio, achar o
primeiro `n` por bisseção. Até 10^12 são 31.347.587 corridas, em uns 2 minutos.

## O que as medidas me corrigiram

- **A varredura em `float` achou 7 trocas de sinal que não existem.** Perto de
  1,94 × 10^11 há corridas em que o termo fica a 10^-9 da assíntota, e a conta em `float`
  erra por uns 2 × 10^-8. Eu esperava que a precisão do `float` sobrasse, já que a
  assíntota ali vale uns 11 milhões. O medidor refaz cada troca em `Decimal` de 50
  algarismos e saiu com `NAO BATE`. Agora, quando a diferença fica abaixo de 10^-6, a
  conta vai para o `Decimal`. O total de trocas continuou 39.090, mas 7 posições mudaram.
- **Escrevi num comentário que a caminhada lê `a(w)` até uns 600 mil.** O programa diz
  51.619 para `n = 10^12`. Eu tinha confundido `a(n)` com `a(a(n))`.

## Rodar

```bash
pip install -e ".[dev]"
pytest                               # a bateria rápida
pytest -m pesado                     # caminhada e trocas até 10^12
python -m golomb                     # a(10^k), k = 1..15
python -m golomb 1000000000000       # um termo
python -m golomb trocas 10000000     # as ondas até 10^7
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `golomb/nucleo.py` | a definição e a fórmula dos blocos |
| `golomb/juiz.py` | Mallows, a caminhada e as impressões da OEIS |
| `golomb/medidas.py` | a assíntota em `Decimal`, as trocas de sinal e as ondas |
| `ferramentas/medidor.py` | imprime as tabelas e sai com erro se algo não bate |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | os casos de 10^12 |

20 testes. MIT.
