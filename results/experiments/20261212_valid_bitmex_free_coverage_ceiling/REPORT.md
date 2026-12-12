# H+1 : la couverture gratuite du carnet ne suffit pas à atteindre 60 %

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Les [échantillons gratuits](https://docs.tardis.dev/historical-data-details/bitmex) sont utiles pour tester un mécanisme. Mais s’il ne modifie les décisions que lorsque l’heure précédente appartient à un jour gratuit, même un oracle répondant juste à chaque fois ne peut combler l’écart à 60 % sur les **43 800 origines**.

| Support optimiste, CUT ailleurs | Heures (part de la cohorte) | Erreurs CUT modifiables | Plafond |
|---|---:|---:|---:|
| Premiers du mois d’avr. 2019 à déc. 2021 | 792 (1,81 %) | 348 | 56,507 % |
| Premiers du mois de juil. à déc. 2021, après changement de lot | 144 (0,33 %) | 72 | 55,879 % |
| Chaque heure juil.–déc. 2021, hypothèse sans trou | 4 414 (10,08 %) | 1 988 | 60,258 % |

Même ce dernier scénario exigerait de récupérer **94,32 % du gain équilibré maximal** sans nouvelle erreur. Toutes ces bornes sont rétrospectives, pas des prévisions. Le [contrôle de deux fenêtres](../20261212_h1_bitmex_quote_lot_pair/REPORT.md) ne garantit pas la couverture optimiste. Garder les jours gratuits pour falsifier ou mesurer une mécanique, pas comme unique voie pour le seuil ; chercher un transfert vers d’autres heures ou une autre source suffisamment couvrante. Aucun téléchargement, ordre, poids, prévision par cas ni accès à la réserve.
