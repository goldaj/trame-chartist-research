# VALID — À J+1, trois experts dépassent 70 % avec les réponses, pas en vote

Rejeu des prédictions gelées et appariement exact. Experts : nombre de retours à l’ouverture, analogues à tempo fixe, analogues à tempo déformable. TWIN est toujours disponible et les seuils ne changent pas.

| Précision directionnelle équilibrée | 2020 (366 jours) | 2021 (365 jours) |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Vote, au moins 2 experts sur 3 contre TWIN | 58,567 % | 53,477 % |
| Unanimité contre TWIN | 57,297 % | 54,841 % |
| Suivre n’importe quel désaccord | 59,055 % | 47,606 % |
| **Oracle qui connaît la réponse** | **77,118 %** | **71,263 %** |

Le menu permet **73 puis 57 réparations** en théorie. En 2021, quand les trois experts contredisent TWIN ensemble, ils réparent **7** cas mais en dégradent **10**. Avec exactement deux, **16** réparés contre **21** dégradés. Et **34** des 57 corrections possibles (60 %) sont portées par un seul expert : le vote majoritaire les ignore toutes. Même le gain du vote sur 2020 ne se répète pas. La prochaine question est quelles variables de contexte distinguent corrections isolées et fausses alertes ; ajouter simplement une règle d’accord ne suffit pas.

Empreintes et BA de chaque parent recoupées, UTC contrôlé. Rejeu `python check.py returns.py analog.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Oracle rétrospectif, pas de 60 % causal, réserve fermée.
