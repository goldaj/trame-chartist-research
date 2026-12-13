# J+1 — Le calendrier hebdomadaire seul laisse très peu de marge

Sur les **1 826 jours** de TWIN (54,521 %), un oracle intervenant seulement au premier minuit suivant l'annonce nominale du jeudi aurait **60,225 % au maximum**. Il lui faudrait **96,05 % du poids des corrections possibles** sans introduire aucune erreur. Le calendrier offre 108 erreurs sur 260 origines, mais aucune méthode pour connaître ces erreurs à l'avance.

| Fenêtres où l'oracle peut changer une décision | Origines | Erreurs accessibles | Plafond sur les 1 826 jours |
|---|---:|---:|---:|
| Vendredi, toutes années | 260 | 108 | 60,225 % |
| Vendredi et samedi, toutes années | 521 | 241 | 67,159 % |
| Vendredi, seulement 2020–21 | 104 | 35 | 56,453 % |
| Vendredi et samedi, seulement 2020–21 | 208 | 81 | 58,902 % |
| Vendredi et samedi, seulement 2020 | 104 | 41 | 56,741 % |

Ces chiffres sont des plafonds pour des **masques de calendrier nominaux**, pas pour toutes les annonces réellement datées. Par exemple, un décalage connu de Thanksgiving est couvert par la bande vendredi–samedi, qui offre aussi l'option généreuse de corriger les deux jours plutôt qu'un seul. Même ainsi, les années 2020–21 ne suffisent pas si le signal n'agit que sur ces deux origines. Évaluer un état vrai restant utile au-delà du jour d'annonce ou une série différente ne serait pas exclu par ce calcul. Pas de nouvel ajustement, mêmes sorties agrégées au rejeu, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
