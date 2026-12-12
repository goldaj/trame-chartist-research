# Le gain brut du témoin quantité est sensible à une journée

[Protocole](PROTOCOL.md) · [Code](check.py) · [Pilote H+1 gelé](../20261212_h1_deribit_expiry_duet_pilot/REPORT.md). Aucun changement de décision ni de réglage.

- Après retrait d'une journée, le gain tombe dans **[−1,24 ; +3,57] points**, positif dans sept retraits sur huit. Le retrait du 1er octobre 2021 inverse le signe : son apport est de cinq erreurs corrigées et aucune ajoutée.
- Par jour isolé, cinq gains et trois pertes ; de −12,70 à +15,63 points sur seulement 23 heures par date.
- En excluant les trois journées 2021, le témoin garde un avantage brut de +1,85 point (11 corrections, 9 nouvelles erreurs sur 115 heures). Ce sous-groupe n'est pas une validation. On ne peut ni retenir une période ni attribuer l'écart à la liquidité ou à un changement de régime à partir de ces dates.

L'origine du petit avantage n'est pas assez stable pour promotion. Pas de retouche des seuils ni de score inédit du projet. Aucune réserve ni prédiction individuelle publiée.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_option_quantity_day_stress/check.py PILOTE_H1 TRANSFERT_GRAMMAIRE GRAMMAIRE_SOURCE RÉPERTOIRE_DÉCOUVERTE RÉPERTOIRE_HUIT_DATES`.