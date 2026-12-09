# D1-829 · M2TWOMARKETS

**Le premier support M2–CPI permettant un essai à deux marchés est qualifié.** En ajoutant les éditions hebdomadaires de 2020, on récupère quatre premiers chiffres mensuels dans la table 1 CVS du H.6 : avril ([14 mai](https://www.federalreserve.gov/releases/h6/20200514/), +6,659 %), mai ([11 juin](https://www.federalreserve.gov/releases/h6/20200611/), +5,040 %), juillet ([13 août](https://www.federalreserve.gov/releases/h6/20200813/), +0,881 %) et août ([10 septembre](https://www.federalreserve.gov/releases/h6/20200910/), +0,464 %). Les éditions voisines antérieures ne contenaient pas le mois correspondant. Juin ne figure ni le 2 ni le 9 juillet : il n’est pas estimé. Dix archives vérifiées, disponibilité prudente le lendemain UTC pour les quatre nouvelles dates. Les pourcentages reflètent le millésime d’époque, pas une série révisée qui remplacerait le passé.

| Support, vintage 2020 ajouté | TRAIN avant avril 2021 purgé | Mois M2 / éditions CPI / couples | Évaluation avril–déc. |
|---|---:|---:|---:|
| BTC/USD + ETH/BTC | **191 jours** | **6 / 8 / 10** | 261 jours |
| Même panel + PAXG, jamais avant cotation | **95 jours** | **3 / 4 / 4** | 261 jours |

Le seuil préparatoire de 90 jours et six éditions distinctes par source est atteint pour les deux marchés, pas pour le TRAIN de trois marchés à cette coupure. Faire commencer le test en juillet donne **185 jours** de TRAIN à trois marchés (7 mois M2, 7 éditions CPI), mais ne laisse que 170 jours de test. L’option frugale défendable est donc d’abord deux marchés avec M2/CPI sur les mêmes dates, témoins isolés et calendrier/âge seul. Sur le même sous-ensemble, le S&P 500 n’est pas encore ajouté. Le nombre de dates excède largement celui des événements : aucune indépendance et aucun gain de direction ne sont démontrés par ce seul audit.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/m2twomarkets_d1_829.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Aucun modèle lancé, aucune donnée individuelle publiée, réserve 2022–26 fermée.
