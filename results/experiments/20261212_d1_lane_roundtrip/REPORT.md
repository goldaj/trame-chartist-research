# D1 : les allers-retours entre deux niveaux hérités ne battent pas TWIN

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 1 785 TRAIN et 1 826 jours appariés. Bande déterminée par les premières 24 h, aucun seuil issu des 24 h suivantes. Précontrôle UTC, échelle, plat, trou, préfixe et collision à marges égales vérifiés.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 54.521 % | 0.247736 |
| bag | 53.521 % | 0.247736 |
| real | 53.639 % | 0.247758 |
| scrambled | 53.512 % | 0.247743 |

**Conclusion.** L'ordre réel affiche +0,119 pt face au sac et +0,127 pt face à la permutation de l’intérieur, mais les intervalles mensuels incluent zéro (respectivement [−0,340 ; +0,603] et [−0,556 ; +0,846]). Face à TWIN, **−0,881 pt [−1,622 ; −0,216]** : 14 réparations pour 30 dégradations. Pas de preuve que les excursions ajoutent quelque chose aux marges. La permutation conserve début et fin, pas les durées des excursions ; elle ne permet pas de généraliser au comportement de tous les seuils.

Rejouer depuis la racine des données qualifiées sur un seul fil CPU. Pas de sélection de seuil sur ces dates, ni profit, ni réserve ouverte.
