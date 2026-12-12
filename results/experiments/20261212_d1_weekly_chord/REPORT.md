# J+1 : le retour à la même phase hebdomadaire ne bat pas TWIN

Cohorte canonique 2017–21 : 1 826 jours, tous couverts. À l'origine, lire les signes des quatre jours de même phase calendaire que la cible, décalés de 7/14/21/28 jours par rapport à celle-ci. Aucune valeur de la cible lue pour coder la phrase.

| Variante | BA | Brier brut | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Même phase | 52,869 % | 0,248251 | 234/260 |
| Phase décalée d'un jour | 53,732 % | 0,247644 | 127/141 |
| Déphasage tournant | 52,749 % | 0,247897 | 140/171 |

Primaire : −1,652 point (IC apparié mensuel 95 % [−4,049 ; +0,630]). Un témoin calendaire change le premier champ sur 1 335 cas. Ni la phase exacte ni ses alternatives ne deviennent des signaux retenus ; ne pas sélectionner d'autres jours avec ces résultats. Précontrôle UTC indépendant et 25 mutations de la clôture cible réussis. Aucun ordre ni accès à la réserve.

Pour rejouer, garder `order_helper.py` de [l'audit des inversions J+1](../20261212_d1_signed_order_inversion/order_helper.py) sur PYTHONPATH avec [le helper TWIN](../20261212_valid_twin_reference_replay/check.py) renommé `twin_input.py`. Depuis le bac : `OPENBLAS_NUM_THREADS=1 python /chemin/check.py`.
