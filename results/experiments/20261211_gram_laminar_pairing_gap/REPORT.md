# GRAM · Frontière du premier appariement croisé forcé

Deux types de mouvements montants ouvrent chacun une parenthèse de leur amplitude. Un baissier ultérieur de la même amplitude peut la fermer, chaque lettre au plus une fois. Deux règles de lecture : nombre maximal de paires sans contrainte, et nombre maximal sans croisement des intervalles (l'imbrication est permise). Fermer au premier préfixe 4–8 où interdire les croisements réduit le maximum. Implémentation : compteur glouton indépendant par type contre récursion par intervalles.

## Contrôles synthétiques

- 65 536 mots, 5 952 fermetures (9,08 %), avec 512 / 896 / 1 248 / 1 536 / 1 760 fermetures aux longueurs 4–8. Deux exécutions identiques.
- 4 026 fermetures sans le motif croisé contigu de longueur quatre dans toute la fenêtre ; ce n'est pas un alias de ce littéral. 00002310 ferme au dernier préfixe par écart 2−1 ; 00002301 a le même histogramme et admet deux appariements emboîtés sans perte.
- Avec types fusionnés, zéro fermeture : pour un type, apparier à chaque fermeture le dernier ouvrant libre obtient le même maximum que le compteur illimité et ne croise aucun intervalle.

## Rejeu prévu

Cas distinct de la simple détection d'un croisement candidat : le croisement doit être nécessaire pour atteindre le maximum. Contrôles préspécifiés : durée sur même masque, comptes seuls, dernière lettre, littéral contigu, inversion du rôle haussier/baissier, et profondeur de la pile. Comparer à l'histogramme total, conserver l'alphabet et les origines UTC. Ne pas assouplir les 40 fermetures TRAIN ; aucun fit BTC aujourd'hui. [Code](../../../research/trame_parallel/gram_laminar_pairing_gap.py) · [Métriques](metrics.json).
