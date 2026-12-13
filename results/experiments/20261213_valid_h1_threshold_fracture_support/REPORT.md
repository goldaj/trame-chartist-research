# VALID · La fracture exacte ne cible pas mieux les erreurs de CUT

Sur les mêmes **8 725** origines admissibles de 2021, les témoins gardent mois, heure UTC et bande de confiance du repère. La précision équilibrée de CUT sur l’année complète est de **53,807 %**.

| Masque réel | Origines | Erreurs CUT | Taux du témoin | Témoins ≥ réel | Plafond sans casse |
|---|---:|---:|---:|---:|---:|
| Toutes fractures exactes | 1 661 | 45,45 % | 46,20 % | 770/999 | 62,426 % |
| Sans équivalent au même instant | 791 | 46,14 % | 46,88 % | 700/999 | 57,975 % |
| Sans équivalent sur deux couples | 185 | 48,65 % | 46,71 % | 311/999 | 54,834 % |

Le dernier sous-ensemble ne suffit pas à atteindre 60 %, même avec un oracle. Sur le masque complet, si l’on inverse **830 décisions sur 1 661**, il faut au moins **685 bonnes inversions (82,53 %)** pour atteindre 60 %, même en donnant aux corrections les classes les plus utiles et aux nouvelles erreurs les moins pénalisantes. Borne optimiste, pas une mesure de sélecteur. Les témoins conservateurs peuvent contenir des dates réelles et ne testent pas une indépendance temporelle. Le résultat ne réfute pas tout modèle utilisant les bougies ; il montre ce que **la seule date de fracture** n’apporte pas. Pas de fit ni réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).