# J+1 : deux échelles complémentaires, aucune coupe résiste à une inversion

Sur 365 cibles 2021, TWIN local **55,698 %** ; **363** origines ont les deux fenêtres complètes. Les plafonds conservant les 365 cibles supposent une correction parfaite aux seules dates détectées.

| Coupe robuste à l'ordre dans chaque paquet | Dates | Erreurs TWIN accessibles | Plafond | Témoin à histogramme identique |
|---|---:|---:|---:|---:|
| M1 | 42 | 16 | 60,097 % | 60,362 % |
| H1 | 51 | 24 | 62,196 % | 62,122 % |
| Au moins une échelle | 87 | 38 | 66,061 % | Non testé |
| Les deux échelles | 6 | 2 | 56,232 % | Non testé |

L'union augmente les occasions, mais n'identifie pas les erreurs. Son plafond demanderait de réaliser au moins **41,5 %** de la masse d'amélioration idéale pour atteindre 60 %. À une seule échelle, l'ordre original ne fait pas nettement mieux que le témoin : M1 a **16** erreurs accessibles contre **17,075** attendues, H1 **24** contre **23,483**. En autorisant une transposition adjacente, les deux découpages tombent à **zéro** sur ce lot. Ce stress test élargi n'est pas un modèle de l'horloge réelle d'un fournisseur.

Aucune modification de TWIN, pas de fit, pas de score directionnel, pas de données réservées. Deux exécutions identiques ; garde UTC et absence d'imputation contrôlées. La prochaine règle doit justifier une information vraiment nouvelle ou un mécanisme de sélection des erreurs, plutôt que réutiliser seulement l'union.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <Bitstamp BTCUSD 2021 M1.csv.gz> <TWIN.npz>`.
