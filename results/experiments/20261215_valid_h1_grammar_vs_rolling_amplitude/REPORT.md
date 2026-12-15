# VALID H+1 — Deux grammaires battent le compteur 90 j pour le token, pas pour le sens

Les labels, timestamps et probabilités de CUT sont vérifiés ligne à ligne, sur 17 520 h par période. Chaque grammaire ajoute une distribution d’amplitude, sans changer aucune décision directionnelle. Le comparateur compte les amplitudes des 90 derniers jours clos par sens. Les chiffres ci-dessous mesurent le **token exact**, pas la précision directionnelle.

| Période | Compteur 90 j | Mouvement en ligne | Gain apparié [IC95 %] | Récurrence en ligne | Gain apparié [IC95 %] |
|---|---:|---:|---:|---:|---:|
| 2018–19 | 40,72 % | 43,26 % | +2,54 [0,98 ; 4,44] | 43,19 % | +2,47 [0,94 ; 4,35] |
| 2020–21 | 33,98 % | 36,14 % | +2,15 [0,62 ; 4,01] | 36,34 % | +2,35 [0,81 ; 4,22] |

Les quatre comparaisons améliorent aussi la log-loss d’amplitude (respectivement 0,07166/0,07133 et 0,03279/0,03177, intervalles positifs). **Ce résultat n’isole pas la valeur de l’apprentissage en ligne** : sur le lot 2018–19, les têtes figées battent déjà le compteur sur le token (43,09 % / 43,17 %). Leur avantage de log-loss reste établi sur les deux lots. La [factorisation parent](../20261215_h1_preq_cut_factorization/REPORT.md) compare séparément figé et en ligne, et trouve surtout un gain de probabilités. Ces deux périodes historiques explorées ne constituent pas une confirmation indépendante.

Garder le compteur comme référence : il écarte l’explication par les seules fréquences récentes, sans écarter un retard réel du dernier token. La direction reste à **57,27 %** et **55,31 %** sur les deux lots locaux. Pas de nouveau seuil, pas de 60 % directionnel, pas de réserve. [Protocole avant mesure](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
