# Excursions ordonnées · Transport H+1

Préenregistrement 560509afc527e3a35a3395bebcdbc3e07271cff7. Transposition des dix bras J+1 sans retune. Commande : `python run.py <janv-juin-2018> <juil-sept-2018> <oct-déc-2018> <2019>` avec les 16 fichiers JSON Bitstamp natifs et SHA vérifiés en code. TRAIN 4215, CAL 4416, deux DEV 1335 chacun ; un CPU, deux replays identiques 2,074 et 1,844 s, 19 683 fixtures et 364 préfixes. 4/4 BA du parent LAST/COUNT8 exactes.

| Fenêtre | LAST | COUNT8 | NET | E | E+NET | AGE | E-LAG7 | E-REVERSE | E-ROT | E-ABS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 | 55,268 | 54,954 | 54,954 | 54,839 | 54,954 | 54,954 | 54,954 | 54,882 | 54,954 |
| 2019NovDec | 57,019 | 57,022 | 57,019 | 57,019 | 57,258 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 |

### Le changement d'échelle n'apporte pas de nouvelle décision utile
- Malgré 102/111 codes E distincts de NET, 953/945 de ROT et 703/730 de LAG, **E, NET, AGE, E-LAG7, E-REVERSE, E-ABS reproduisent exactement LAST sur 2670 origines**. E-REVERSE est une bijection, pas un témoin indépendant.
- E+NET change 10 puis 11 décisions : 4R/6D et 7R/4D ; BA 54,839 / 57,258 %, bornes -0,471 / -0,142 pp contre LAST. Pas de gain robuste. COUNT8 précédent meilleur sur première fenêtre, aucun candidat nouveau n'établit de gain transporté.
- AGE donne 267/1068 et 268/1067 fins anciennes/récentes sans égalités. Au total quatre puis trois vecteurs différents sur dix bras. La morphologie n'est pas forcément un changement de décision.
- J1 E-ABS avait une borne positive contre LAST en 2019 mais pas contre retard et chute récente ; H1 confirme l'inactivité de ce champ. Ne pas retoucher les seuils/longueurs. Aucun objectif 60% confirmé, pas de signal exploitable ni conclusion de rentabilité. CUT non reproduit sur les origines exactes ; réserve 2022–26 fermée.

[METRICS.json](METRICS.json) : agrégats, supports et comparaisons par blocs, aucun prix, poids ni sortie par cas.
