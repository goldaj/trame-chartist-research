# J+1 — la grammaire émet de nouveau, sans gain de direction

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [D1-738 ANTIPHON](../20261209_s3r_d1_antiphon/REPORT.md)

À seuil fixe 2, zéro émission MONITOR ; la reproduction avec repli garanti donne **exactement TWIN**, et non un score altéré par l'intercept. La médiane ancienne (2013–14) du ratio parmi les déplacements non nuls vaut **11,843**. Une fois gelée, elle donne **48,82 %** de bits hauts sur ces heures en MONITOR et réactive **1 612/1 826** clauses.

| Bras | TRAIN / MONITOR admissibles | BA sur 1 826 | BA sur mêmes 1 400 fermetures |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,263 % |
| Vrai, ajusté sur ses propres fermetures | 565 / 1 612 | 54,546 % | 54,349 % |
| Veille, ajustée sur ses propres fermetures | 445 / 1 579 | 53,664 % | 53,250 % |
| Vrai, ajustement et décisions appariés | 371 / 1 400 | 53,080 % | 52,457 % |
| Veille, ajustement et décisions appariés | 371 / 1 400 | 53,749 % | 53,201 % |

Le +0,026 point brut contre TWIN n'établit rien ; surtout, le vrai perd contre le retard sur support **et** apprentissage identiques. Les bits de veille sont utilisés uniquement lorsque son jour entier offre les ratios nécessaires ; le témoin est conservateur et les deux bras comparés ont les mêmes dates. La désaturation résout le problème de représentation, pas celui de l'information directionnelle. Pas de nouveau seuil sur ces dates. Deux ajustements reproduits exactement, garde UTC réussie, réserve fermée.