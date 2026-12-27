# Graphe des facteurs multi-actifs J+1

[Protocole](PROTOCOL.md) gelé au commit 4f34f49c41a937e73618815ae32c513463b11ec8. 56 ajustements, fixtures PASS : 16 états, sommes des arbres égales à 1, permutation des pairs préservant STAR et échangeant PATH/PATH-REV, préfixe causal. 16 fichiers historiques hashés, pas de nouvel accès. BA en %.

| Cible/fenêtre | TRAIN | TEST | LAST | COUNT-FLAT | COUNT-PROJ | FULL | STAR | PATH | PATH-REV |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 354 | 365 | 51.005 | 51.968 | 51.968 | 51.420 | 48.362 | 51.754 | 51.171 |
| ETH 2019–2019 | 354 | 365 | 56.510 | 53.396 | 53.396 | 53.836 | 53.992 | 52.563 | 52.563 |
| XRP 2019–2019 | 354 | 365 | 58.100 | 56.689 | 56.689 | 57.119 | 57.707 | 56.712 | 56.757 |
| LTC 2019–2019 | 354 | 365 | 53.709 | 53.724 | 53.724 | 56.344 | 54.557 | 54.662 | 51.471 |
| BTC 2020–2021 | 719 | 731 | 57.362 | 59.011 | 59.011 | 57.193 | 57.325 | 56.032 | 56.789 |
| ETH 2020–2021 | 719 | 731 | 55.271 | 55.506 | 55.506 | 53.351 | 55.382 | 55.880 | 53.958 |
| XRP 2020–2021 | 719 | 731 | 56.684 | 57.538 | 57.538 | 56.875 | 57.538 | 57.288 | 56.554 |
| LTC 2020–2021 | 719 | 731 | 53.245 | 51.533 | 51.533 | 53.628 | 52.418 | 52.394 | 52.416 |

BTC COUNT-FLAT et COUNT-PROJ exactement mêmes décisions sur les deux fenêtres (réparations et dégradations toutes nulles vs COUNT), reproduisent 59,011 % sur 2020/21, pas un lot indépendant, 51,968 % en 2019. STAR 57,325 %, FULL 57,193 %, PATH 56,032 %, PATH-REV 56,789 % en 2020/21, tous sous COUNT. Aucun arbre ne domine LAST avec borne positive sur les huit couples. LTC FULL dépasse COUNT mais pas LAST avec borne positive aux deux fenêtres. La factorisation normalisée ne récupère pas le gain du comptage de pairs. Pas de preuve d'indépendance des pairs, ni de causalité économique. [Agrégats par classe](metrics.json), [code](run.py), aucun prix/poids/décision individuelle. Pas de promotion ni de réserve.
