# J+1 · Réapprendre les poids change 133 décisions, sans gain robuste

| Token exact : signe TWIN et quartile d’amplitude | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| Moyenne égale de quatre experts figés | 55 (15,03 %) | 66 (18,08 %) |
| Poids appris après chaque réponse | 58 (15,85 %) | 66 (18,08 %) |
| Compteur figé par régime de dispersion | 52 (14,21 %) | 62 (16,99 %) |
| Sélecteur rétrospectif des quatre modes | 121 (33,06 %) | 140 (38,36 %) |

La mise à jour apprend **qui écouter** ; les quatre experts n’apprennent rien sur MONITOR. Elle change le quartile estimé 80 fois en 2020 et 53 en 2021 par rapport à la moyenne, pour **+3 et 0 tokens exacts**. Les intervalles mensuels appariés recouvrent zéro dans les deux lots (−1,63 à +3,30 et −2,20 à +1,93 points). La log-perte s’améliore légèrement en 2020, de 1,3582 à 1,3537, mais se dégrade en 2021, de 1,3712 à 1,3753. La pondération ne bat pas le meilleur membre retrospectif de chaque lot sur les deux années : le ratio retardé fait 67 en 2020. L’oracle connaît les vérités ; ne pas présenter ses chiffres comme des prévisions. La direction TWIN est inchangée.

Précontrôle UTC et mutation des réponses futures passés. La réserve reste fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis le dossier des entrées qualifiées.
