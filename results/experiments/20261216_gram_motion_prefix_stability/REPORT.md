# GRAM — Un budget choisi avant le segment évite de réécrire les tokens
Énumération de **65 536** chemins de huit pas. Entre le cinquième et le huitième pas :

| Découpage | Tokens déjà émis au cinquième pas | Révisions |
|---|---:|---:|
| Deux pas fixes | 131 072 | 0 |
| Budget adapté par le dernier token clos | 123 648 | 0 |
| Premier tiers de la variation totale visible | 65 536 | **47 360 (72,27 %)** |

Le découpage à budget s'adapte malgré l'absence de révisions : sur les 25 déplacements finaux possibles, une classe peut admettre jusqu'à **64 séquences de fins** différentes contre une pour la coupe fixe. Multiplier les déplacements et budgets ensemble par sept conserve les signatures. Le premier tiers de variation totale n'est pas un découpeur de flux si le « total » continue à évoluer ; il est utilisable seulement sur une fenêtre déjà close, pas pour remplacer des tokens émis.

Pour un test marché, garder la distinction entre **temps d'arrivée du token** et **horizon du label** : deux grammaires peuvent découper différemment, mais une comparaison H+1 doit être notée sur les mêmes origines et la même vérité. Aucun score de marché ; pas de réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Décomptes](results.json).
