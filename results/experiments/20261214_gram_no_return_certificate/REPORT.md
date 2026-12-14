# GRAM · La non-clôture peut devenir un token avant l’expiration

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Tous les 65 536 mots synthétiques d’un alphabet à quatre gestes ; horizons de clôture 4, 6 ou 8. À chaque préfixe, le certificat direct retrouve exactement l’ensemble des continuations inspecté par force exhaustive, sans jamais annoncer d’échec avant une fermeture réelle.

| Parseur | Sans clôture | Certifié avant le geste 8 | Part des non-clôtures connues d’avance |
|---|---:|---:|---:|
| Pile | 60 240 | 59 520 | 98,80 % |
| File | 60 244 | 59 536 | 98,82 % |
| Contenu seul | 53 308 | 47 728 | 89,53 % |

Dès le geste 5, l’ordre strict élimine déjà 43 008 chemins pour chaque variante, contre 19 200 pour le contenu seul. Aucune exclusion plus tôt : à quatre gestes le front 8 peut encore être complété. La plus forte couverture traduit ici principalement la sévérité de la règle, pas une information financière. Le test suivant comparerait un token d’échec daté au témoin **même durée et mêmes origines** qui ignore l’échec, ainsi qu’au même token livré seulement en fin de fenêtre. La fenêtre et la cible de prévision resteraient fixes, quel que soit le moment d’émission. `python check.py` ; aucun cours, fit ou score BTC.
