# Transport H+1 de la grille marginalisée

Préenregistrement [`075bd5c41a59519f44e2935f1a0e4e8e1a7a5111`](https://github.com/goldaj/trame-chartist-research/commit/075bd5c41a59519f44e2935f1a0e4e8e1a7a5111). 14 ajustements, 8758 TRAIN / 2924 DEV, deux segments 1462 chacun, seize archives Bitstamp natives SHA-256 vérifiées, fixture de franchissement exact PASS, deux exécutions identiques. Cible BTC exacte inchangée, réserve fermée.

| Bras | BA % | Borne gain vs LAST pp | Bascules | Réparations | Dommages | Tokens mixtes | Label futur discordant* |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 56.078 | 0.000 | 0 | 0 | 0 | 0 | — |
| EXACT-TERNARY | 56.041 | -0.140 | 3 | 1 | 2 | 0 | 0 |
| P0-1 | 56.061 | -0.287 | 24 | 12 | 12 | 0 | 13 |
| P05-1 | 55.957 | -0.416 | 25 | 11 | 14 | 0 | 17 |
| HARD-1 | 56.102 | -0.317 | 34 | 17 | 17 | 0 | 34 |
| MIX-1 | 56.041 | -0.140 | 3 | 1 | 2 | 71 | 13 |
| P0-10 | 55.542 | -1.251 | 163 | 72 | 91 | 0 | 163 |
| P05-10 | 56.022 | -0.704 | 165 | 80 | 85 | 0 | 165 |
| HARD-10 | 55.331 | -1.676 | 333 | 159 | 174 | 0 | 324 |
| MIX-10 | 56.013 | -0.202 | 6 | 2 | 4 | 654 | 169 |
| P0-100 | 52.409 | -5.195 | 963 | 418 | 545 | 0 | 963 |
| P05-100 | 51.691 | -5.880 | 964 | 408 | 556 | 0 | 965 |
| HARD-100 | 49.896 | -7.731 | 1332 | 562 | 770 | 0 | 1333 |
| MIX-100 | 56.308 | -0.303 | 85 | 45 | 40 | 2727 | 1116 |

* Seulement diagnostic si l'on substituait une étiquette à la vraie cible : phase fixe, seuil HARD, ou mode du token MIX. Aucun de ces labels alternatifs n'a servi à entraîner ou évaluer la BA.

| Bras MIX | Borne vs phase0 | Borne vs phase0,5 | Borne vs HARD |
|---|---:|---:|---:|
| MIX-1 | -0.290 | -0.157 | -0.403 |
| MIX-10 | -0.174 | -0.658 | -0.214 |
| MIX-100 | 2.518 | 3.250 | 5.071 |

**Conclusion utile :** la représentation MIX100 rend la grammaire nettement moins sensible à la résolution de 100bp (56,308 % contre phases fixes 52,409/51,691 %, seuil HARD 49,896 %, bornes d'avantage respectives +2,518/+3,250/+5,071 pp). Mais le témoin LAST sans grille fait 56,078 %, l'écart de MIX100 n'est que +0,231 pp avec borne −0,303 pp. 2727/2924 tokens mixtes et 85 bascules (45 réparations/40 dommages). En J+1 MIX100 avait quatre réparations récentes mais perdait dans les autres périodes ; un témoin faiblement déformé n'est pas le témoin à battre. L'architecture atténue une perte créée par la représentation arbitraire, aucun gain robuste au-delà de l'information initiale.

MIX1 reproduit le même score et comptes de bascules que EXACT-TERNARY, MIX10 n'apporte pas de gain. À 100bp les labels changeraient massivement si on quantifiait la cible : 963/965 avec les phases fixes et 1333 avec HARD. Ce n'est pas une nouvelle définition du succès. Tous les contrôles portent sur le signe original. Reproduction `python runner.py H1_Q1Q2 H1_Q3 H1_Q4 H1_2019`. Source Bitstamp, code/agrégats seulement ; CUT non apparié. Aucune promotion.
