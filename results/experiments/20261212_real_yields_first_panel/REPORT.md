# Taux réels : le premier pilote ne bat ni CUT ni TWIN

[Protocole](PROTOCOL.md) · [Périmètre partiel gelé](PILOTE_PARTIEL.md) · [Code](pilot.py) · [Mesures](PILOT_METRICS.json). Quatre fichiers annuels du [Trésor américain](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed) vérifiés : 1 002 séances avec 5/10/30 ans, 2015–16 pour le correcteur fixe et 2017/2021 en test. Date disponible **simulée** au lendemain 06:00 UTC, pas de lecture au jour de cotation. Variations excluant les trous et la rupture de méthode. Support commun avant repli : 17 088 h, 712 jours. Aucun score sur la réserve.

| Signal | H+1, 17 088 heures | J+1, 712 jours |
|---|---:|---:|
| Repère BTC | 53,714 % | 56,094 % |
| Niveau réel 10 ans | 53,575 % | 55,506 % |
| Variation 10 ans (1 et 5 séances) | 53,703 % | 55,211 % |
| Pentes 5–10 et 10–30 | 53,571 % | 49,993 % |
| Fusion | 53,576 % | 49,678 % |
| Calendrier/âge seuls | 53,563 % | 52,538 % |
| Fusion retardée d'une séance | 53,559 % | 50,095 % |

La fusion perd **0,139 point** à H+1 (IC 95 % par mois **[−0,355 ; +0,089]**) et **6,415 points** à J+1 **[−10,409 ; −1,788]** sur le support commun. Elle ne bat pas le même signal retardé de façon établie. Le 10 ans seul est moins défavorable à J+1, mais ne bat pas TWIN. En remettant le repère partout où les taux manquent : fusion **55,670 % contre 55,714 %** sur 43 800 h, **52,268 % contre 54,521 %** sur 1 826 jours. À H+1 le niveau seul améliore très légèrement le Brier mais pas la direction. On ne promeut rien ; les résultats concernent 2017 et 2021, pas tous les régimes.

Pour rejouer, récupérer les XML du Trésor bornés aux quatre années et vérifier les empreintes des mesures. Depuis le corpus Bitstamp et le repère épinglés : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/pilot.py h1 CHEMIN_XML`, puis `d1`. Standardisation TRAIN, contrôles des références, UTC et garde. Aucun prix, score par cas ou ordre publié.
