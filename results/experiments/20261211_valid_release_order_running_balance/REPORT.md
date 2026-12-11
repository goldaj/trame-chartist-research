# VALID · Équilibre robuste ou ordre favorable : deux questions différentes

[Fixture GRAM](../20261211_gram_release_order_running_balance/REPORT.md) vérifiée par énumération indépendante des permutations et affectation directe des heures, sans réutiliser le graphe ni la programmation dynamique. Pour une permutation, attribuer à chaque événement la borne basse maximale vue jusque-là ; si cette valeur dépasse sa borne haute, un événement précédent devait légalement passer après lui. Sinon la permutation est réalisable, avec départage libre des égalités.

| Tri par borne basse | Robuste | Fragile | Impossible |
|---|---:|---:|---:|
| Cumul jamais négatif | 128 | 192 | 0 |
| Au moins un déficit | 0 | 328 | 632 |

Le tri par borne basse seule perd 328 configurations fragiles réellement récupérables et ne distingue pas 192 positives fragiles de 128 robustes. Les largeurs sont synthétiques ; aucune annonce macro n'est déduite. Au port BTC, distinguer la morphologie issue d'une incertitude **simulée** d'un carnet à disponibilité mesurée. [Code indépendant](../../../research/trame_parallel/valid_release_order_running_balance.py).