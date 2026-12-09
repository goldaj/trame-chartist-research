# D1-820 · SUFFIXVERDICT

**Toutes les meilleures lectures d’un fragment peuvent finir sur la même lettre, sans mieux prédire le BTC.** On lit les signes du corps et des mèches dans l’ordre, en autorisant l’omission de lettres. On ferme lorsque, tout en s’allongeant, les plus longues lectures communes passent de deux fins possibles à une seule. Le signe du terminal est calculé sur l’ensemble des solutions optimales, pas sur un choix arbitraire. Dans la fixture, les deux mots `++-++-+-++` et `++-++--+-+` gardent les deux fins à la neuvième lettre (longueur 8), puis ne gardent que « + » à la dixième (longueur 9). Vérifié par énumération exhaustive sur 32 paires de mots courts et leurs préfixes.

| Règle | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, levée d’ambiguïté avec allongement | 1 816 (99,45 %) | 51,190 % | 52,894 % |
| M5, même règle | 1 822 (99,78 %) | 53,164 % | 53,825 % |
| M1, premier terminal unanime à longueur ≥4 | 1 826 | 52,136 % | 53,587 % |
| M1, première longueur 4 | 1 826 | 52,314 % | 53,519 % |
| TWIN gelé | — | 54,521 % | 54,521 % |

Le TRAIN long ajoute 506 fermetures M1 (549 → 1 055), améliore ce bras de 1,70 point mais ne comble pas l’écart à TWIN. Départager les alignements repousse la fermeture moyenne vers 23 min contre 9 min pour le premier terminal unanime. Le principal fait **−1,627 point contre TWIN** (IC95 % par mois **[−2,662 ; −0,633]**) sans gain de direction. La règle répond à un critère d’encodage (lire sans ambiguïté le signe terminal) mais ne valide pas l’usage de ce signe pour la prévision.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/suffixverdict_d1_820.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées, réserve 2022–26 fermée.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/suffixverdict_d1_820.py /tmp/trame-suffixverdict
```
