# D1-627 CARRYBRIDGE — ETH/BTC de part et d'autre du règlement de financement

**Pas de gain.** À même support, séparer le mouvement relatif ETH/BTC d'avant et d'après les échéances de financement obtient 53,790 %, contre 55,497 % pour TWIN. Aucun témoin ne valide ce couplage.

| Variante | Sur les mêmes 600 jours | Sur les 1 826 origines |
|---|---:|---:|
| TWIN | 55,497 % | 54,521 % |
| Marges seules | 54,867 % | 54,317 % |
| Financement décalé | 54,671 % | 54,249 % |
| Seulement après règlement | 53,944 % | 54,012 % |
| Avant puis après | 53,790 % | 53,961 % |

714 jours couverts et 600 ajustés, dont 585 avec une inversion de signe dans au moins une des six paires. Candidat principal : 46 corrections et 56 dégradations. Delta apparié vs TWIN −1,706 point, IC mensuel 95 % [−4,776 ; +1,860] ; vs financement décalé −0,881 [−2,991 ; +1,348]. Les rendements utilisent les clôtures (k−7h, k−1h) et (k+1h, k+7h), pas la bougie à k. Les observations sont recouvrantes et ne prouvent aucun effet du règlement sur le prix ; une inversion est uniquement un changement de signe du rendement relatif.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/carrybridge_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.carrybridge_d1 sortie`. Vérifié : bornes exactes de cotations, règlement avant l'origine, mutation future et règlement strictement nécessaire. Deux replays exacts (0,67 et 0,50 s), aucun score sur la réserve 2022–26, aucun ordre, aucun PnL.