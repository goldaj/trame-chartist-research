# GRAM · Après un trou, certifier le fragment plutôt que deviner sa frontière

Sur 32 768 couples mot–position de trou, propager les deux états possibles permet d'attester la reprise **en deux lectures ou moins dans 52,8 % des cas** pour la coupe au changement de signe et **64,1 %** avec un ancrage toutes les huit lectures. L’ancrage ajoute 1 496 frontières sur 4 096 mots complets (+6,3 % par rapport à la coupe événementielle) et donne une garantie de huit lectures sans deuxième trou, même sur une suite constante. Justification : la prochaine ancre ouvre un fragment à un indice connu indépendamment de l'état entrant. Dans le test fini, 1 024 cas hybrides ne sont pas encore certifiés en fin de fenêtre; il ne faut pas les compter comme reprises.

| Règle | Certifié en 1 lecture | En 2 ou moins | En fin de mot | Faux certificat si l'on ne regarde que le signe terminal |
|---|---:|---:|---:|---:|
| Grille globale de 4 | 100 % | 100 % | 100 % | 0 % |
| Événement + plafond 4 | 5,6 % | 52,8 % | 94,2 % | 94,4 % |
| Événement + plafond 4 + ancre 8 | 16,4 % | 64,1 % | 96,9 % | 83,6 % |

Le témoin grille retrouve la future règle de coupe très vite par construction. L’état testé ne mémorise que le début, le dernier signe et la longueur : il ne restaure pas l'histogramme, l'aire ni le contenu du fragment perdu. Pour une grammaire qui les utilise, inclure ces champs dans l'état ou ne pas réutiliser le fragment avant la prochaine ancre. Avec deux états au plus, le coût de maintien est faible pour un seul trou binaire; pas d'extrapolation à des trous répétés.

[Protocole](PROTOCOL.md) gelé au commit `a6462ca0ea808a168d0889b826d0fac0478893ba`. Exécution `python check.py`, [comptes](metrics.json). Aucun marché, score BTC ou accès à la réserve.