# H1 · Le certificat TRAIN reste essentiellement inactif

[Protocole avant test](PROTOCOL.md), version `70368b6f58188d0683efb6a2f0d2145d227e1d9b`. 16/16 SHA sources vérifiées, 4 215 TRAIN et 4 416 CAL laissées hors fit ; 1 335 + 1 335 origines communes. 19 683 fixtures d'excursion, 4 704 fixtures exactes des bornes d'échange et 364 contrôles de préfixe. Deux replays identiques 7,446/7,622 s ; SHA-256 `3fc3122ce73e699cf531fc6bcb0b6d0441d698cd71c43f4d6d102c29682ca64c`. 164 scores (20/20 BA parent exactes, 144 nouveaux). Réserve fermée.

| Donneur | Août–sept. brut | CERT1 | CERT2 | Nov.–déc. brut | CERT1 | CERT2 |
|---|---:|---:|---:|---:|---:|---:|
| COUNT8 | 55.268 % | 54.954 % | 54.954 % | 57.022 % | 57.019 % | 57.019 % |
| NET | 54.954 % | 54.954 % | 54.954 % | 57.019 % | 57.019 % | 57.019 % |
| E | 54.954 % | 54.954 % | 54.954 % | 57.019 % | 57.019 % | 57.019 % |
| E+NET | 54.839 % | 54.839 % | 54.954 % | 57.258 % | 57.258 % | 57.019 % |
| AGE | 54.954 % | 54.954 % | 54.954 % | 57.019 % | 57.019 % | 57.019 % |
| E-LAG7 | 54.954 % | 54.954 % | 54.954 % | 57.019 % | 57.019 % | 57.019 % |
| E-REVERSE | 54.954 % | 54.954 % | 54.954 % | 57.019 % | 57.019 % | 57.019 % |
| E-ROT | 54.882 % | 54.882 % | 54.882 % | 57.019 % | 57.019 % | 57.019 % |
| E-ABS | 54.954 % | 54.954 % | 54.954 % | 57.019 % | 57.019 % | 57.019 % |

LAST 54,954 % puis 57,019 %. **32/36 CERT donnent exactement LAST** (aucune intervention), 30/36 donnent exactement le donneur. Les quatre CERT actifs sont E+NET B1 sur les deux fenêtres (10 et 11 décisions modifiées) et E-ROT B1/B2 uniquement août–septembre (une mauvaise décision). E+NET B2, certificat appliqué à 17/18 états TRAIN, écarte les 10/11 interventions ; B1 garde toutes les 18 catégories, 54,839 % et 57,258 % (4R6D et 7R4D, bornes −0,471/−0,142 points vs LAST). Le changement du budget ne sélectionne aucun sous-ensemble utile, il supprime les désaccords. COUNT8 : 14/18 états certifiés B1/B2, support égal mais masque différent sur 44 puis21 origines ; aucun désaccord retenu (0/4 puis0/2). Ses trois témoins SUPPORT/LAG/INVERSE répètent les quatre réparations et zéro dégradation d'août–sept. (55,268 %, borne +0,0775 point) ; six comparaisons redondantes, aucune en novembre–décembre. **0/36 CERT à borne positive vs LAST**, aucun gain contre les cinq témoins, pas de transport. Les bornes sont exactes pour la perturbation spécifiée, pas une confiance statistique sur la direction future. Ne pas augmenter B ni retoucher la porte sur ces fenêtres. [Code](run.py) · [Agrégats](METRICS.json).
