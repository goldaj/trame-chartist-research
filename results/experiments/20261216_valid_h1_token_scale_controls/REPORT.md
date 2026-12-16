# VALID · Le contexte 24 h prédit mieux l’amplitude que la dernière bougie seule

| Token exact conjoint | 2020, 8 688 h | 2021, 8 760 h |
|---|---:|---:|
| Médiane des 24 dernières heures | **19,636 %** | **19,658 %** |
| Même contexte observé une semaine avant | 17,484 % | 18,185 % |
| Quartile de la dernière vraie heure | 17,426 % | 15,080 % |
| Compteur global figé à support égal | 17,323 % | 12,066 % |

Le contexte actuel gagne **187 et 129 tokens** face au décalage d’une semaine, **192 et 401** face à la seule dernière amplitude. Retirer n’importe lequel des douze mois laisse le gain positif contre ces deux témoins. La log-perte d’amplitude est également meilleure. La précision équilibrée entre quatre amplitudes passe à **35,77 % et 30,91 %** contre 32,16 % et 28,52 % avec la dernière amplitude. Cela ne corrige pas la classe 2 : elle n’est émise par aucun des trois modèles à contexte, et une partie des gains se concentre dans les deux classes hautes. Le compteur global à support égal choisit une autre classe qu’au pilote, parce que les fréquences TRAIN sont presque ex æquo ; les témoins à contexte sont plus probants que cette comparaison globale.

Même signe CUT, aucun avantage directionnel. Comparaison sur les **mêmes années exploratoires** que le pilote, pas une validation sur une période indépendante. [Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json), commande `PYTHONPATH=. python check.py frozen_loader.py`. Réserve fermée.
