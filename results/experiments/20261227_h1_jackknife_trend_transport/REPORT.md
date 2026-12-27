# Transfert H+1 de la tendance robuste

Protocole avant fit 31b2648e3d3473b6d1baeeb1bcdc6b6646e96b81. 16 SHA,512 fixtures miroir, deux replays identiques et 8750 TRAIN, 2908 DEV (1454+1454). 8 fits,16 évaluations. OLS centrée numériquement et horloge d'origine conservée après retrait.

| Fenêtre | N | JACK vs OLS (tokens) | JACK vs inversion | LAST | JACKKNIFE | JOINT |
|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1454 | 236 | 1302 | 54,871 % | 54,871 % | 54,938 % |
| 2019NovDec | 1454 | 266 | 1260 | 57,089 % | 57,089 % | 57,089 % |

THEIL-SEN et KENDALL : zéro discordance TRAIN et TEST et même vecteur de décisions. Ici leur signe est un alias pour les cohortes utilisées, contrairement au long TRAIN D1. Six bras autres que JOINT exactement LAST sur 2908 heures, même le témoin inversé. JOINT modifie une seule direction août/septembre (une réparation, borne descriptive 0), aucune nov/déc. Aucun gain transporté malgré 502 tokens JACK/OLS discordants ; 14 états JOINT présents TRAIN. Ne pas augmenter les seuils ou sélectionner une réparation isolée sur ce lot. CUT gelé non apparié, réserve fermée, pas de validation indépendante. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
