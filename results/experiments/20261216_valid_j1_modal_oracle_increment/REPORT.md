# VALID — Le token modal ajoute des cas corrigibles, même sans réapprentissage

| Oreille supplémentaire sur l’oracle à trois experts J+1 | 2020 | 2021 |
|---|---:|---:|
| Erreurs que le menu original ne peut pas corriger | 107 | 131 |
| Token modal conditionnel, figé : nouvelles corrections possibles | 16 | 28 |
| Token modal conditionnel, en ligne : nouvelles corrections possibles | 16 | 27 |
| En ligne et communes au pont signé | 1 | 6 |
| En ligne et absentes du pont signé | 15 | 21 |
| Plafond des trois anciens, du pont et du modal en ligne | 78,172 % | 74,420 % |

Ces chiffres supposent de reconnaître a posteriori le meilleur expert sans erreur. Faible recouvrement avec le pont, mais compter des désaccords ne suffit pas pour conclure à l'apport d'un signal indépendant : le token utilise toujours les mêmes prix BTC et son mode seul est sous TWIN. La version figée couvre autant ou davantage de jours que celle qui se met à jour. Donc l’incrément oracle ne démontre ni l'efficacité du retour de la vérité ni une compétence d’arbitrage. Prochain témoin : permuter le placement du même nombre de désaccords en conservant le mois, la direction de TWIN et le motif des anciens.

Précontrôle UTC, rapprochement exact des labels, seuils et prédictions parentes; réserve fermée. Rejouer comme [le pont](../20261216_valid_j1_signed_bridge_increment/REPORT.md), en ajoutant à côté le [script du token modal](../20261216_d1_token_modal_replay/check.py) renommé `daily_modal.py`, octets intacts. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
