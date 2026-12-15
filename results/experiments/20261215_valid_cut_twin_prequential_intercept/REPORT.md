# VALID — Apprendre le biais après chaque clôture n’améliore pas CUT ou TWIN

Témoin sans nouvelle donnée : une seule correction uniforme de probabilité, moyenne des erreurs signées sur 90 jours, au seuil natif. Elle est figée sur 2019, recalculée après les réponses closes, ou recalculée avec un jour de retard. Direction, précision équilibrée :

| Lot | Référence | Correction figée | Après chaque réponse | Avec un jour de retard |
|---|---:|---:|---:|---:|
| H+1 2020, 8 760 cibles | 56,830 % | 56,011 % | 56,778 % | 56,861 % |
| H+1 2021, 8 760 cibles | 53,807 % | 53,218 % | 53,744 % | 53,822 % |
| J+1 2020, 366 cibles | 56,652 % | 50,000 % | 52,267 % | 52,827 % |
| J+1 2021, 365 cibles | 55,698 % | 50,000 % | 51,673 % | 54,134 % |

Actualiser limite la dégradation par rapport à la correction figée, mais **ne bat la référence brute sur aucun lot**. Aucun gain de Brier face à la référence brute non plus ; la dégradation J+1 2021 est la seule dont l’IC mensuel apparié exclut zéro. Le contrôle retardé donne une meilleure direction sur les quatre lots ; les écarts horaires vs référence restent minuscules et exploratoires. Les éditions venues après une lacune du pack ne sont pas remplies.

La correction J+1 en ligne répare 59/41 erreurs et en crée 71/56. En choisissant avec les réponses les seules bascules qui réparent, les plafonds sont 72,26 % et 66,97 % ; c’est l’illustration d’un biais de sélection, pas un nouveau modèle. La boucle « prédire → vérifier → entraîner » est valide et le test de mutation future passe ; **c’est la correction uniforme qui échoue**, pas le principe d’apprendre sur chaque réponse. Garder comme témoin face à une mise à jour qui dépend de la grammaire ou du contexte.

Packs gelés vérifiés, réserve fermée, calcul un fil sous verrou VALID depuis la racine des packs : `python check.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
