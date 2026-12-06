# Cycle 65 · TACET : la durée des minutes sans mouvement

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/a170759ea6b49c8ef08c17a1dda2fd1637407dfb/research/s3r_exotic/PROTOCOL_65_TACET.md). Le token sépare la part et la durée des pauses de leur association avec les quatre transitions de signe. Les témoins redistribuent exactement les mêmes durées aux mêmes transitions, sans les réordonner.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT + pauses sans ordre | 55,70 % |
| TACET, pauses affectées aux 4 transitions observées | 55,68 % |
| TACET frugal | 55,69 % |
| Témoin par rotation | 55,70 % |
| Témoin par tri | 55,70 % |

Le nombre et la durée des pauses n'améliorent pas CUT sur ce protocole; associer la durée aux transitions réelles fait moins bien que les deux réaffectations dans les cinq années. Delta face à CUT : −0,036 point (IC apparié 95 % −0,148 à +0,071). Le Brier de TACET est 0,245674, contre 0,245642 pour CUT. Le critère préspecifié échoue. Une clôture stable peut cacher des transactions pendant la minute : ces pauses décrivent le prix observé, pas l'absence de cotation ou d'activité.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture de permutations de durée, pauses de bord, série plate, invariance d'échelle et future et neutralité d'une lacune; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.tacet --out exotic65`

**Suite possible :** mesurer à quelles échelles des variations opposées se compensent. Comparer les résumés de compensation par fenêtres adjacentes à des fenêtres décalées et à un ordre des mêmes retours permuté, sans changer l'horizon prédit.
