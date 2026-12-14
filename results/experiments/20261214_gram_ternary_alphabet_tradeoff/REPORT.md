# GRAM · Doubler le vocabulaire rend le token plus riche, mais pas plus fréquent

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes exacts](metrics.json)

| Magnitudes possibles par signe | Émissions au pas 6 | Orientation non nulle parmi émissions | Orientations non nulles parmi tous les chemins | Témoin trié parmi tous les chemins |
|---:|---:|---:|---:|---:|
| 1 | 3.1250 % | 0.00 % | 0.0000 % | 0.0000 % |
| 2 | 0.8789 % | 0.00 % | 0.0000 % | 0.0000 % |
| 3 | 0.5787 % | 26.67 % | 0.1543 % | 0.0000 % |
| 4 | 0.4059 % | 45.11 % | 0.1831 % | 0.0549 % |
| 8 | 0.1416 % | 73.54 % | 0.1041 % | 0.0738 % |
| 16 | 0.0417 % | 87.12 % | 0.0363 % | 0.0314 % |
| 32 | 0.0113 % | 93.65 % | 0.0106 % | 0.0099 % |

Le taux total de polarités non nulles est maximal à quatre magnitudes **dans cette grille synthétique**. À 32 magnitudes, 93,65 % des émissions ont un signe, mais seulement 0,0106 % de l’ensemble des chemins. Le verrou exact des trois sommes rend la frontière de plus en plus rare, même si les tokens qui survivent deviennent plus distincts. Le témoin trié peut désormais lui aussi donner une orientation non nulle ; ne pas écarter ce contrôle au prétexte qu’il était tout à zéro avec quatre lettres totales.

Calcul : pour chaque somme non nulle, si elle a n paires possibles, n³ donne les triplets de phases. Les triplets à trois moments distincts suivent l’inclusion-exclusion, avec multiplicités des moments du témoin trié. L’énumération exhaustive des petits alphabets et le doublement des amplitudes vérifient les comptes. Une future comparaison sur données réelles doit fixer l’alphabet avant test et rapporter à la fois couverture et diversité ; 4 n’est pas un seuil recommandé d’après ce jeu uniforme. Aucun marché, label ni score.
