# H+1 · Exclure l’alias majoritaire ne révèle pas de signal de direction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | CUT | Aire toutes émissions | Aire traversante | Dernier pas inversé, même masque | Net, même masque | Borne basse aire traversante − CUT |
|---|---:|---:|---:|---:|---:|---:|---:|
| long | 2020 | 56.819 % | 56.891 % | 56.751 % | 56.740 % | 56.808 % | -0.150 pt |
| long | 2021 | 53.813 % | 53.676 % | 53.699 % | 53.687 % | 53.791 % | -0.206 pt |
| near | 2021 | 53.813 % | 53.594 % | 53.744 % | 53.676 % | 53.664 % | -0.172 pt |

Sur 5 834 et 5 187 émissions, 928 et 938 traversent la fraction finale ; 649 et 587 de ces excursions ne sont pas un simple dernier pas inversé. L’identité de la [preuve synthétique](../20261214_gram_rational_share_alias/REPORT.md) est vérifiée sur chaque émission non traversante. Le décodeur de l’aire sur toutes émissions reproduit les scores initiaux.

La restriction laisse de vrais cas structurellement distincts, mais l’aire traversante ne bat pas CUT, y compris avec l’ajustement récent. Avec TRAIN long, 6 corrections/12 dégradations en 2020 et 7/17 en 2021. À front et masque identiques, le dernier pas inversé reste dans le même ordre de grandeur. Ne pas promouvoir. Garde des clôtures, miroir et référence CUT vérifiés. Aucun prix, cas unitaire, réserve ni ordre.
