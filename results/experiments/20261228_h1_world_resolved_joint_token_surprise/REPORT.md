# H+1 · transfert de la surprise du token monde résolu

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/8547c069759ac553b698a322c18a87bec6839ece/results/experiments/20261228_h1_world_resolved_joint_token_surprise/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

33 évaluations, 12 SHA, 128 fixtures de monde uniforme/vide, 1 429 TRAIN et 1 429 DEV sur trois actifs, fenêtre commune de 35h. ETH/LTC/BTC, token monde 8 états, 30 transitions résolues avant t, contexte retardé deux heures ou codes retardés d'une heure. Le trou d'octobre n'entre pas dans un historique admissible.

| Cible | LAST | COUNT | COND-CHANGE | UNCOND-JOINT | Borne UNCOND vs COUNT | LAG2-CHANGE |
|---|---:|---:|---:|---:|---:|---:|
| BTC | 56,902 | 55,510 | 54,696 | 57,341 | 0,900 | 56,622 |
| LTC | 53,355 | 53,355 | 53,158 | 53,098 | -0,726 | 51,207 |
| ETH | 55,160 | 54,392 | 53,927 | 54,750 | 0,003 | 54,588 |

Pour BTC, le code COND-CHANGE diffère de LAG2-CHANGE sur 481 origines, de son retard sur 724, et COND-JOINT diffère du code non conditionné sur 339. Le signal de transition qui arrivait à 59,507 % J+1 ne se transpose pas : 54,696 % vs COUNT 55,510 %, −13 réponses, borne −1,944. UNCOND-JOINT 57,341 % vs COUNT, +25 réponses, borne +0,900 mais LAST 56,902 % est déjà meilleur que COUNT, et UNCOND-JOINT le dépasse seulement de six réponses avec borne -0,057. Il n'y a pas de validation robuste de l'amélioration de LAST. ETH UNCOND-JOINT +5 réponses face à COUNT mais LAST est supérieur ; LTC STALE-CHANGE seulement légèrement au-dessus du repère. Pas de transfert du contraste de surprise conditionnelle.

Ce changement de cadence et de panel n'est pas une validation indépendante (mêmes actifs corrélés, valeurs passées). Aucun nouveau réglage à partir de ces résultats. CUT/TWIN descriptifs, vecteurs non appariés, aucune réserve ni prix, poids, prévision individuelle ou ordre publié.
