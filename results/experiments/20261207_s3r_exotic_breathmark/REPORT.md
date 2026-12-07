# H1-252 BREATHMARK — combien de temps le prix tient un niveau ?

[Protocole gelé](../../../research/s3r_exotic/PROTOCOL_252_BREATHMARK.md) · [Code](../../../research/s3r_exotic/breathmark_h1_252.py) · [Métriques](metrics.json)

Sur 43 800 origines horaires BTC Bitstamp 2017–21, fenêtres exactes partout et 43 056 ajustables après minimum TRAIN. Un token de 32 champs code occupation, tenue maximale, tenue finale et fréquence d'entrée pour huit zones relatives. La mesure ne dépend pas de l'unité de prix.

| Variante | Exactitude équilibrée | Brier | Décisions changées vs CUT |
|---|---:|---:|---:|
| CUT22 | 55,714 % | 0,245642 | 0 |
| BREATHMARK | 55,612 % | 0,245633 | 778 |
| Occupation seule | 55,670 % | 0,245648 | 418 |
| Rotation | 55,646 % | 0,245634 | 600 |
| Inversion temporelle | 55,654 % | 0,245645 | 603 |

Écart −0,102 point contre CUT, intervalle apparié mensuel 95 % [−0,217 ; +0,016] point ; 20 mois gagnés sur 59. Tous les témoins gardent un meilleur score directionnel. La petite baisse de Brier n'établit pas l'utilité de l'ordre (rotation quasi identique). La grammaire change seulement 1,777 % du poids équilibré : même sans erreur sur ces changements, ces décisions ne suffiraient pas à atteindre 60 %. Ne pas élargir ce pilote sur ce seul résultat.

Le premier cas de contrôle synthétique sinusoïdal n'exposait pas de différence à l'inversion ; remplacé avant la lecture des résultats par une rampe qui la rend observable. Cas à longueurs connues, invariance d'échelle, isolement du futur et rejet d'un trou vérifiés. Deux exécutions identiques octet pour octet (métriques et prédictions conservées en privé). Aucune année réservée ouverte, aucune inférence de rentabilité.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.breathmark_h1_252 --out exotic252` depuis une copie munie du cache H1 épinglé et de la référence CUT du cycle 54.
