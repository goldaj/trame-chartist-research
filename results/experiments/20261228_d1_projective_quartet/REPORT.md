# Birapport projectif de quatre clôtures : invariance sans gain stable

[Protocole avant fit](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Gel](https://github.com/goldaj/trame-chartist-research/commit/6e91028f4678985277fecc03bc25ab443acff511)

625 quadruplets synthétiques, invariance exacte sous transformation affine positive, homographie croissante x/(1+x) et reversal ; 75/75 ordres faibles représentés, COARSE constant à ordre faible identique. Pour l'homographie, f(x)−f(y)=(x−y)/((1+x)(1+y)), donc les quatre facteurs s'annulent dans le quotient hors dégénérescence ; les égalités restent égales. Les fixtures couvrent 9/12 codes fins (les frontières −1,1/2,2 ne sont pas atteintes par cette grille). Ce n'est pas une qualification exhaustive de tous les seuils ; aucune retouche de ceux-ci après fit. Un reversal intégral est un alias et non un placebo indépendant.

| DEV | LAST | ORDER | COARSE | FINE | FINE-LAG | ORDER-FINE |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 50,887 | 48,912 | 48,609 | 49,872 | 51,570 |
| 2016 | 53,068 | 47,527 | 50,559 | 51,951 | 46,667 | 48,168 |
| 2017 | 46,597 | 48,705 | 54,322 | 49,317 | 45,952 | 49,457 |
| 2018 | 55,632 | 45,738 | 45,597 | 50,957 | 49,814 | 48,447 |
| 2019 | 51,005 | 54,514 | 50,672 | 51,585 | 49,725 | 50,840 |
| 2020–21 | 57,362 | 51,509 | 55,150 | 52,554 | 52,355 | 50,899 |

BA en %. 36 évaluations. En 2017, COARSE 54,322 % vs LAST 46,597 %, bornes +3,299 pp contre LAST, +0,356 contre ORDER et +3,349 contre FINE-LAG. Ne pas traiter cet effet comme une découverte : COARSE ne contient aucune distinction de magnitude, étant une compression de l'ordre. En 2018 COARSE 45,597 % ; en 2020/21 55,150 % vs LAST 57,362 %, borne −4,334 pp. FINE 52,554 %, FINE-LAG 52,355 %, borne −3,413 pp contre le lag ; ORDER-FINE 50,899 %. Les codes fins et leur combinaison ne battent pas le témoin causal simple. 91 clés ORDER-FINE utilisées sur 1 800 nominales en TRAIN 2020/21, aucune clé DEV inédite ; le nombre d'états nominaux surestime la variété réalisable. Les probabilités équilibrées ne constituent pas une estimation calibrée des fréquences brutes. Aucun transport, aucune promotion ni réserve ouverte.
