# VALID · Le résultat calendrier se dégrade quand l’horloge est décalée

Même cohorte H1 (8 759 origines en 2021), sept documents, **2 187 combinaisons exhaustives** par cellule, toutes à support égal. Fractions = calendriers de contrôle atteignant au moins le même plafond d’oracle.

| Retard supplémentaire | 3 h : témoins | 24 h : témoins | Plafond réel 24 h |
|---:|---:|---:|---:|
| 0 h | 81/2 187 | 0/2 187 | 54,841 % |
| 1 h | 399/2 187 | 2/2 187 | 54,818 % |
| 2 h | 1299/2 187 | 116/2 187 | 54,795 % |

Sans retard ajouté, le maximum des témoins à 24 h n’est sous la vraie valeur que de **0,007 point** ; deux heures de plus suffisent à réduire nettement la séparation (116 témoins). Ces sept documents ne suffisent pas à établir un avantage transférable et le plafond n'est pas un score prédictif. Aucun modèle, texte des minutes ni accès à la réserve. [Protocole](PROTOCOL.md) · [Code](exact.py) · [Agrégats](metrics.json).