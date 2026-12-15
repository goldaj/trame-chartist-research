# GRAM · La convention de contact explique plus de coupures que la mémoire seule

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Même grille de 100 000 mots synthétiques que [la comparaison locale/globale](../20261214_gram_body_graph_local_vs_global/REPORT.md), deux paramètres croisés. Toute connexion du nouveau corps exige toujours un recouvrement de largeur positive.

| Mémoire | Contact des anciens îlots autorisé | Vide strict entre anciens îlots |
|---|---:|---:|
| Deux derniers corps | 25 524 | 5 400 |
| Toutes composantes | 26 598 | 4 890 |

À convention **contact** fixée, changer la mémoire déplace 15 050 fronts ; à convention **vide strict** fixée, seulement 3 806. Changer les deux ensemble (local strict → global contact, comme dans le [pilote D1](../20261215_d1_body_graph_global/REPORT.md)) change 23 258 fronts dans la grille. Cela ne décompose pas les différences réelles du pilote, mais montre qu’on ne peut pas les attribuer à la mémoire seule. À mémoire globale fixée, changer le contact modifie 21 740 fronts ; à mémoire locale fixée, 20 148.

Le prochain test devrait tenir l’écart strict constant dans les deux bras et compter séparément la fréquence des contacts exacts dans les chiffres de marché avant toute conclusion. Les bornes entières du corpus multiplient ces contacts ; aucun taux financier déduit. Préfixes vérifiés ; `python check.py`.
