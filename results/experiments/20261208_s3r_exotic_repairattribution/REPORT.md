# H1-701 REPAIRATTRIBUTION — le plafond ne mesure pas le signal

**L'ordre exact des extrêmes n'explique pas à lui seul la complémentarité observée.** Des 311 corrections nouvelles de l'ordre strict, 127 existaient déjà dans le témoin OHLC dix minutes et 184 en diffèrent. Mais un ordre décalé donne 299 corrections, dont **194 propres** par rapport au même témoin. Sur les **40 960** heures où l'ancien panel est unanime avec CUT, ces variantes dégradent toutes plus de décisions qu'elles n'en corrigent.

| Variante | Score obtenu | Corrections / dégradations hors désaccord ancien | Corrections propres vs OHLC seul | Plafond avec les huit variantes |
|---|---:|---:|---:|---:|
| OHLC dix minutes | 55,648 % | 151 / 164 | 0 | 59,194 % |
| Première touche | 55,593 % | 266 / 283 | 138 | 59,458 % |
| Ordre strict | 55,638 % | 311 / 325 | 184 | 59,561 % |
| Ordre décalé | 55,512 % | 299 / 345 | 194 | 59,534 % |
| Volume exact | 55,633 % | 279 / 293 | 157 | 59,487 % |
| Horloge uniforme | 55,640 % | 297 / 303 | 173 | 59,528 % |
| Volume décalé | 55,650 % | 304 / 313 | 186 | 59,544 % |

CUT = 55,714 % sur 43 800 origines. Ancien plafond 58,850 %, avec 1 371 cas réparables. L'ordre strict et les marges seules divergent sur 895 directions. L'ancien panneau est celui de H1-681, pas les douze variantes du plafond de H1-690.

**Témoin de hasard.** Pour chacun des 200 tirages, inverser exactement 1 520 décisions dans les mêmes strates mois × sens de CUT, dans le support H1-682 et sans utiliser la cible pour tirer. Médiane : 615 corrections nouvelles (quantiles 5–95 % : 583–640) et 785 dégradations (755–815). Pourtant un arbitre qui connaît les réponses produirait **60,256 %** de médiane (60,184–60,315 %). Les nombres de l'ordre strict ne sont donc pas la preuve d'une information exploitable ; et dépasser 60 % dans ce jeu n'améliore pas la prévision. Témoin illustratif, pas un test de significativité ni une méthode à sélectionner. En priorité, juger les candidats sur l'effet signé apparié et l'arbitrage causal, pas sur l'union des corrections.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/repairattribution_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine disposant des archives légitimes : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.repairattribution_h1 sortie`. Contrôle d'alignement dates, cibles, prévalences, scores de base et empreintes des archives. Deux JSON identiques (0,60 et 0,56 s), aucun réentraînement, aucune réserve 2022–26 ni donnée individuelle publiée.