# D1 : exiger l’accord entre époques réduit les bascules, mais conserve les mauvaises

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Précontrôle D1 UTC réussi. 1 785 TRAIN, 1 826 MONITOR, mêmes 12 champs. Deux experts de 892 et 893 dates, effectifs par classe identiques entre découpage par époque et réparti. Transformateur commun ajusté intégralement sur TRAIN.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 54.521 % | 0.247736 |
| era_mean | 53.554 % | 0.247917 |
| era_gate | 54.105 % | 0.247833 |
| spread_mean | 53.207 % | 0.248044 |
| spread_gate | 54.232 % | 0.247854 |

**Conclusion.** L’accord chronologique ramène vers TWIN par rapport à la moyenne, mais ne le bat pas : **−0,415 pt** (IC95 mensuel [−0,766 ; −0,084]). Le verrou rejette 1 412 corrections proposées avant seuil (77,3 %) contre 929 (50,9 %) pour les experts dispersés. Sur les onze décisions qui changent par rapport à TWIN, **2 sont des réparations, 9 sont des dégradations**. L’accord ne sélectionne donc pas ici les erreurs réparables. Face à l’accord dispersé l’écart est −0,127 pt (IC [−0,780 ; +0,583]). Ce n’est ni une mesure générale de la stabilité des marchés ni une raison d’ajuster le seuil sur ces dates.

Rejouer depuis la racine des données qualifiées sur un seul fil CPU. Les groupes et le transformateur n’utilisent ni labels ni données de MONITOR, excepté les entrées causales au moment de la prévision. Réserve fermée.
