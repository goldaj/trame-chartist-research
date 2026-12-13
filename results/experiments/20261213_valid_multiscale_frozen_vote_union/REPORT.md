# Multi-échelle · Un meilleur arbitre ne suffirait pas avec les votes actuels

On a rejoué les trois correcteurs figés, sur les mêmes cibles 2021 : **8 760 heures et 365 jours**. Les corrections, nouvelles erreurs et scores de chaque bras reproduisent les résultats publiés. Cette fois, la même heure ou journée corrigée par plusieurs bras ne compte qu’une fois.

| Horizon | Erreurs sur le masque exact | Erreurs corrigées par au moins un vote | Dont corrigées par les trois | Plafond de l’arbitre parfait |
|---|---:|---:|---:|---:|
| H+1 | 755 | **168** | 77 | **55,722 %** |
| J+1 | 40 | **4** | 2 | **56,794 %** |

Le premier plafond (62,426 % et 66,717 %) autorisait à retourner le repère sur n’importe quelle erreur du masque. L’arbitre réel est limité à ce que les trois correcteurs savent déjà émettre : même avec l’élimination parfaite de toutes les nouvelles erreurs, il manquerait **au moins 370 nouvelles bonnes décisions H+1 et 12 J+1**, au poids de classe le plus favorable. Sans même connaître les recouvrements, la somme des bonnes corrections donnerait au plus 58,056 % et 57,945 %. **Un nouveau sélecteur entre ces seules sorties ne peut pas atteindre 60 %.** Il faudra des sorties réellement complémentaires avant d'investir dans l'arbitrage.

Les SHA-256 des scripts sources sont `4d97895845883e628780e2b9dc4de8ae30b06d125a05fe774d53d7dddfb1928a` (H1) et `f87946675c2c70d1e84c935f730319357061edafccabb794695d60461c736077` (D1). Rejeu hors réserve, précontrôle UTC D1 ; seuls les agrégats sont écrits. `aggregate.py <source replay.py> <SHA> <h1|d1> <dossier M1> <archive CUT/TWIN>`. [Protocole](PROTOCOL.md) · [Code](aggregate.py) · [Mesures](metrics.json).