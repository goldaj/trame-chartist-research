# WORLD · 43 % des directions USD/JPY diffèrent même avec deux fenêtres de 24 h

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Rejeu descriptif des ancres [17 h Tokyo et 16 h New York](../20261215_world_usdjpy_two_close_clocks/REPORT.md), sur la même archive USD/JPY bid de 2021. Aucun nouvel ajustement.

| Support | Paires | Directions différentes | Deux bords opposés parmi les désaccords |
|---|---:|---:|---:|
| Toutes les dates communes | 206 | 88 (42,72 %) | 66 |
| Durées exactement 24 h dans les deux horloges | 166 | 72 (43,37 %) | 56 |
| Autres durées | 40 | 16 (40,00 %) | 10 |
| Sous-ensemble 24 h, aucune minute manquante sur l’union | 5 | 2 | 0 |

La séparation des durées n’efface donc pas le désaccord. Sur les **21/166** cas où le mouvement du cœur partagé domine les deux bords, aucun désaccord : identité algébrique vérifiée, pas résultat appris. Les bords opposés sont fréquents mais pas nécessaires (16 des 72 cas ont une autre configuration). Une seule paire de 24 h comporte une somme exactement nulle dans une horloge : hors ce cas, 71/165 divergent.

**Couverture :** seules cinq paires garantissent ici une ligne à chaque minute de l’union. Les fenêtres principales disposent des ancres nécessaires au signe de clôture, mais ne permettent pas d’inférer la trajectoire intégrale minute par minute ; absence de ligne et interruption du marché ne sont pas synonymes. Ne jamais utiliser un désaccord qui n’est connu qu’après réalisation pour filtrer ou entraîner une prévision à l’origine. Rejeu `python check.py DOSSIER_ZIPS`. Aucun prix, cas, score BTC ou accès réservé.
