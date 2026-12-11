# H+1 · Le changement anonyme de premier n’améliore pas CUT

Sur **17 386 heures appariées** du MONITOR 2019–2021 (592 dates sources distinctes), la [lettre de changement de premier](../20261211_gram_proxy_fixed_turnover/REPORT.md) donne **55,444 %** contre **55,802 % CUT**, **55,521 %** pour une table CUT seule, **55,669 %** pour tout spot et **55,777 %** pour le témoin plus retardé. Elle renverse 704 décisions, corrige **322** erreurs et en crée **382**. Brier : **0,245459** contre **0,245436 CUT** ; pas d’amélioration de ce critère non plus.

Le bras robuste a accès aux observations après une garde supposée de **8 jours**, le témoin après **15**. Il s’agit d’un stress test d’archives, pas d’une validation de l’heure de publication ou des valeurs d’époque. La robustesse au changement de proxy protège le sens du token, **pas** son pouvoir prédictif. À l’issue de ce test, ne pas promouvoir le signal ni retoucher le délai.

11 841 heures TRAIN, six cellules admises pour le bras principal, mêmes dates de contrôle, étiquettes MONITOR inversées sans effet sur les sorties, deux exécutions identiques. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). Prix hors dépôt, réserve fermée.
