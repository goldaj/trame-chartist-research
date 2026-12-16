# J+1 · L’accélération par rang ne change aucune direction

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,65 % | 55,70 % |
| Rang des rendements horaires signés, réappris | 56,65 % | 55,70 % |
| Même ordre, figé | 56,65 % | 55,70 % |
| Comparaison entre les deux moitiés seulement | 56,65 % | 55,43 % |
| Ordre tourné de huit heures | 56,97 % | 55,70 % |
| Ordre des amplitudes seules | 55,94 % | 54,90 % |

Le rang signé produit 334 / 323 jours neutres (91 % / 88 %), mais change encore 81 / 94 étiquettes face à la rotation. **Aucune direction ne change** contre TWIN. En 2021, les probabilités s’améliorent un peu : Brier de 0,249353, contre 0,249603 pour la recalibration par le signe seul et 0,249370 quand les comptes du rang sont figés. En 2020, la Brier ordonnée 0,242678 est légèrement meilleure que le signe seul 0,242700, mais moins bonne que les témoins tourné et amplitude. La petite baisse de Brier n’établit pas une amélioration directionnelle ni un mécanisme indépendant de l’ordre sur les deux lots.

Dans la fixture, inverser les mêmes rendements donne des signes opposés. Précontrôle UTC et tests de mutation des réponses après coupure réussis. Aucun balayage des niveaux ni réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
