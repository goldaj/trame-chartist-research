# Nouveauté du suffixe causal H+1

Préenregistré avant calcul ([protocole](PROTOCOL.md), commit 1d5efa14c5a2f4a8ef6d3c3dede6924f9a652749). 16 SHA d'archives contrôlés, 1 024 fixtures/10 240 préfixes, 972 différences finales identiques à J+1 ; dictionnaire et énumération exacte concordent. 16 évaluations et deux sorties identiques.

| DEV | TRAIN | N | LAST | COUNT8 | NOVEL | REVERSE | BAG | JOINT | LAG | GAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 8686 | 1390 | 54,792 % | 54,861 % | 54,786 % | 54,861 % | 54,724 % | 54,937 % | 54,792 % | 54,786 % |
| 2019NovDec | 8686 | 1390 | 56,844 % | 56,698 % | 56,771 % | 56,771 % | 56,844 % | 56,700 % | 56,844 % | 56,700 % |

## Conclusions

- NOVEL n'est pas un alias des témoins : 834/874 codes distincts de REVERSE, 1 087/1 047 de BAG, 1 043/974 de LAG. Mais NOVEL n'ajoute qu'une réparation et une nuisance au premier bloc, une nuisance au second. LAG exact LAST sur les deux fenêtres.
- JOINT 54,937 % vs LAST 54,792 % sur août–septembre (4R2H, borne −0,082 pp), puis 56,700 % vs LAST 56,844 % (0R2H, borne −0,297 pp). 34/162 combinaisons nominales présentes TRAIN, une origine DEV non vue dans le premier bloc. Les témoins simples restent indispensables. Aucune borne positive robuste vs LAST ou COUNT8.
- Pas de transport du bénéfice partiel du feedback quotidien, qui n'est pas testé ici ; ce sont les bras gelés à support commun. Aucun 60 % confirmé, réserve 2022–26 fermée. Ne pas retoucher les huit bras sur ces fenêtres.

[Code](run.py) · [Agrégats](metrics.json), sans cours, prévisions individuelles ou modèles publiés.
