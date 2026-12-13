# D1 · L’arrondi du funding n’affecte pas l’agrégat de minuit de D1-80

**Zéro changement** de date ou de moyenne : les 2 193 événements donnent 731 journées à trois calculs, dont 730 admissibles avant 2022. Les **703 fenêtres** à 27 jours du canal financement sont exactement les mêmes avec l’horodatage d’origine ou le regroupement à l'heure entière. Le test d'origine croise aussi le marché, donc ces 703 fenêtres ne sont pas son nombre d'origines ajustables.

La garde d’une heure appliquée à la dernière observation laisse toujours **presque sept heures ou plus** avant minuit UTC (marge minimale **6 h 59 min 59,957 s**). Le défaut potentiel qui avance [674 valeurs H+1](../20261213_h1_funding_calc_clock/REPORT.md) ne change donc pas les entrées de [D1-80](../20261206_s3r_d1_funding/REPORT.md) par ce mécanisme. Aucune conclusion sur une origine journalière décalée, des sous-phrases H1 ou l'heure de réception historique.

Deux replays et précontrôle UTC, archive 2020–21 seulement et maturité vérifiée par empreinte. Les bornes de 2022 servent uniquement à exclure les origines. Aucun fit, prix, label ou recalcul d’une BA. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). `OPENBLAS_NUM_THREADS=1 python <chemin-vers-replay.py>` depuis le checkout des entrées.
