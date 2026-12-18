# TRAME J+1 : ordre signé dans douze paires d'heures

**Pas de gain.** À dates identiques, ce token donne **53,982 %** de BA, contre **56,317 %** pour TWIN, **55,909 %** pour le témoin statique et **54,705 %** après inversion fixe de certaines paires. Ces inversions conservent les déplacements de chaque paire mais changent la position du premier ou second rendement. Le contraste réel − TWIN est de −2,335 points, IC 95 % apparié [−5,934 ; +1,207].

| Variante | 2020 | 2021 | Réparées / introduites contre TWIN |
|---|---:|---:|---:|
| TWIN | 56,652 % | 55,698 % | — |
| Statiques | 55,849 % | 56,219 % | 48 / 53 |
| Paires réelles | 54,216 % | 53,758 % | 65 / 83 |
| Paires permutées | 55,869 % | 53,999 % | 56 / 70 |

1 092 dates TRAIN, 731 dates MONITOR, labels vérifiés sur les clôtures. Aucun gain retenu ; l'intervalle ne permet pas non plus de conclure à une dégradation générale. Aucun réglage après lecture des résultats, réserve 2022–26 fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <daily39.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreintes avant calcul : protocole `e02d1bd7143206c194dfcaa1f697bbe1bca441de401cbfe7f8172ca80238b79b` ; code `528e93d75412ff3ebf8c96d5b9b90f99b7177e546751582361efe6d6b5af8f04`. Pas de données ou de prédictions individuelles publiées.
