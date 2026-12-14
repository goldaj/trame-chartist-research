# Hausse de l’engagement brut CFTC : le signal frais est moins bon que son retard

Sur **1 826 jours**, **185** éditions passent le filtre d'horloge dont **91** avec hausse de l'engagement brut (49,19 %). La grammaire des hausses d'engagement brut fait **54,148 %** contre **54,521 % TWIN**, 18 corrections et 25 torts. Le net sans restriction fait **54,114 %** ; sur les 91 mêmes origines, son vote est identique par construction (le brut n'agit que sur le déclenchement). Même le plafond sans tort de cette restriction est **55,521 %**.

Sur les **89** origines où le contrôle est possible, le net frais fait **54,156 %** (17/24), le net de l'édition précédente **55,122 %** (29/18). Ce meilleur chiffre sur un seul lot et peu de semaines n’est ni une promotion ni une preuve que le retard soit prédictif ; il réfute surtout l'avantage du signal frais dans cette comparaison. Série CFTC et contrat d'horloge COTMARGIN réutilisés, jour NY de la trace d'édition + deux jours, puis première origine UTC postérieure : il ne s'agit pas d'une attestation au niveau de la minute ou d'un contrôle des révisions de chaque valeur.

Empreintes dans [metrics.json](metrics.json), trois fixtures UTC passées, pas de fit, pas de points par cas ni de réserve. Rejeu depuis le corpus pré-2022 et les modules d'audit COTMARGIN : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python replay.py .`.
