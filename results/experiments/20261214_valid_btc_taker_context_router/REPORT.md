# Flux BTC pour l’aiguillage à chaque prévision : pas de gain fiable

Menu à seuils natifs, consensus/dissidence comme témoins, un classifieur par horizon entraîné au T4 2020 seulement. Le routeur peut garder ou changer de branche à **chaque origine**. Les lignes ci-dessous sont appariées, même support, même embargo d'une heure. Le comité retenu contient 6 branches à H+1 et 5 à J+1 (hors référence).

| Variante | H+1, 8 532 h | J+1, 350 j |
|---|---:|---:|
| CUT / TWIN | 53,724 % | 56,627 % |
| Dissidence seule | 53,516 % | 54,781 % |
| + Variation du prix | 53,661 % | 55,672 % |
| + Part acheteur pondérée par volume | 53,840 % | 55,938 % |
| + Moyenne horaire à poids égaux | 53,745 % | 55,353 % |
| + Part pondérée retardée de 24 h | 53,696 % | 54,794 % |

Le flux pondéré contemporain fait 242 réparations / 229 dégâts à H+1, mais l'IC95 % du gain contre CUT est [−0,416 ; +0,611] points. À J+1 il sous-performe TWIN (51/53). L'oracle du masque de dissidence (86,669 / 85,414 %) n'est **pas** un score prévisionnel : il voit la réponse. La lecture de volume agrégé n'est pas une preuve de l'ordre des transactions au carnet. La variante pondérée ne doit pas être promue ni retouchée sur 2021.

Fixtures de pondération et d'invariance à un changement postérieur à l'origine exécutées ; clôtures contiguës, volumes, bornes temporelles et empreintes vérifiés. Aucune réserve ni publication par heure/jour. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python valid_btc_taker_context_router.py RACINE MANIFESTE.json SEUILS_NATIFS.json`. Environnement cloud NumPy/scikit-learn, régularisation et graine explicites dans le code.
