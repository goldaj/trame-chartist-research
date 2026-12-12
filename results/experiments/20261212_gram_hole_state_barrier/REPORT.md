# Une donnée manquante n'est pas zéro : conserver les fermetures possibles

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 16 384 mots synthétiques de sept signes, dont 14 197 avec au moins une inconnue. Le parseur propage exactement tous les signes permis au prochain pas, en distinguant états ouverts (cumul courant) et états absorbants (première sortie, avec date et signe). Sur les 16 384 mots ses ensembles sont égaux à ceux de l'énumération de toutes les complétions. Un certificat exact déjà émis ne bouge jamais.

| État à la fin de la fenêtre | Nombre |
|---|---:|
| Toujours ouvert | 746 |
| Ouvert ou fermé selon la complétion | 9 680 |
| Forcément fermé, signe ambigu | 498 |
| Forcément fermé, signe certain mais date ambiguë | 992 |
| Date et signe certains | 4 468 |

Remplacer les trous par zéro choisit une complétion possible, **pas** une observation : dans **10 178/16 384** mots le statut ou la direction affichés comme certains ne le sont pas. **5 388** sorties datées par ce témoin n'ont pas une date garantie. On n'affirme pas que l'imputation était systématiquement fausse, seulement qu'elle invente une certitude. La classe « fermé, signe certain » peut être utile sans attribuer rétroactivement une date aux signaux.

Résultat structurel dépendant de l'alphabet et de la borne ±1 des symboles manquants. Quand la borne n'est pas justifiée, conserver le statut manquant, pas une tranche simulée. Pour un futur essai sur données couvrant plusieurs actifs : inclure témoins de masque seul, même cohorte et règles de disponibilité ; ne pas assimiler certitude de structure à prédictibilité du BTC. Rejeu `python check.py`, aucune donnée ni réserve.