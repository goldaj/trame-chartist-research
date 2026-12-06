# Cycle 01 · DR8 sur BTC H1 : 53,35 %, pas de gain de l’âge

Protocole [gelé avant le calcul](https://github.com/goldaj/trame-chartist-research/blob/4daa36daa97c8c85b02a3b0a71efedd5a69efb83/research/s3r_exotic/PROTOCOL_01_DR8.md). Comparaison exploratoire pré-2022, mêmes origines et cible pour tous les bras ci-dessous. Le point 53,90 % du R-G1 sur 1 024 origines de l’ancien panel est contextuel seulement, pas directement comparable.

| Bras | Direction équilibrée | IC 95 % mensuel | Brier (plus bas = mieux) |
| --- | ---: | ---: | ---: |
| Fréquence TRAIN | 50,00 % | 50,00–50,00 % | 0,249874 |
| Signe courant | 53,18 % | 52,27–54,12 % | 0,249103 |
| Signe du dernier choc | 53,35 % | 52,60–54,06 % | 0,249085 |
| Ridge 20 | 53,13 % | 52,35–53,93 % | 0,249231 |
| DR8 placebo | 48,74 % | 47,99–49,52 % | 0,249976 |
| DR8 complet | 53,35 % | 52,60–54,06 % | 0,249409 |

DR8 vs signe courant : +0,16 pp, IC apparié [−0,56 ; +0,89] pp. DR8 vs Ridge : +0,22 pp. L’âge ne change **aucune décision finale** (table de seuil TRAIN : tous les âges de même signe du choc restent du même côté), et détériore le Brier face à ce signe seul. Candidat non promu. Le placebo un peu sous 50 % est un seul contrôle à rotation prédéterminée, pas une distribution nulle. Pas de preuve de stabilité ni de rentabilité.

**Cohorte causale.** 60 779 TRAIN et 17 520 MONITOR (24 mois), toutes cibles horaires observables. Trois plats sur MONITOR, un seul cas MONITOR avec volume cible nul, 74 sur TRAIN. Pour DR8, écarter après coup ce cas MONITOR change le point de −0,0025 pp; le nouveau panel complet n'est pas le panel échantillonné historique. H1 était le seul horizon primaire. Aucune cible 2022–26 calculée.

**Reproduction.** Depuis la racine, avec le fichier épinglé du [manifeste](../../../research/s3r_btc/README.md) dans `input/`, Python 3.12.16 et NumPy 2.3.5 :

```sh
OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.dr8 --out exotic01 --check-only
OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.dr8 --out exotic01
```

Deux exécutions identiques octet pour octet pour les agrégats et l’archive locale de prédictions. Empreintes du code, corpus et prédictions dans [metrics.json](metrics.json). Cas bruts hors Git. Aucune donnée ni poids ajouté au dépôt. 

**Suite prévue, pas exécutée.** Cycle de forme ordinale ou de persistance multifenêtre, puis contrôle de niveaux à largeur et masque appariés face à une copie de champs. Conserver une échelle de capacité (très compacte → riche) et réentraîner les références historiques sur une cohorte commune avant de classer. Aucun déverrouillage d’un jeu réservé à la suite de ce résultat.
