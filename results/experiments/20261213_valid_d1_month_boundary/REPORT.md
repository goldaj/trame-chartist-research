# VALID · Origine ou fin de cible : 60 jours changent de bloc

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/4d00611f508b957a31570e8a30764c6e75ffa3a6) · [Code](check.py). Même TWIN **54,521 %**, mêmes 1 826 jours et mêmes décisions que [l’audit multi-blocs](../20261213_valid_benchmark_variance_blocks/REPORT.md). Les 60 fins au premier jour du mois changent de bloc lorsqu’on revient à l’origine de la prévision. Il y a 61 blocs en date d’origine, dont un d’un seul jour au bord du support ; en fin de cible, 60 blocs et 28 jours minimum.

| Graine | IC mensuel ancré origine | IC mensuel ancré fin | Variance fin/origine |
|---|---:|---:|---:|
| 20261213 | [52,331 ; 56,646] % | [52,421 ; 56,597] % | 0,967 |
| 20261214 | [52,355 ; 56,656] % | [52,353 ; 56,642] % | 0,985 |

20 000 rééchantillonnages par cellule ; deux exécutions identiques. Ce changement de mois a un effet modeste ici et ne déplace pas le score brut. Il combine un déplacement interne et un bloc de bord différent : il ne permet pas de créditer l’un des deux mécanismes séparément. Ce sont des IC bilatéraux historiques du repère, pas des IC d’un gain ni des intervalles confirmatoires. Conserver l’origine en analyse principale ; ne pas choisir l’intervalle le plus étroit après calcul. Aucun prix ou résultat par jour publié, réserve fermée.
