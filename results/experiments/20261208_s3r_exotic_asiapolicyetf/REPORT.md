# H1-693 ASIAPOLICYETF — même plafond, autre mandat

[Protocole](PROTOCOL.md) gelé avant l’audit (09d19cedd8be27dbad5b1fc6a1be641490d83e76). Trois décisions de la Banque du Japon étudiées, pas de cours ni d'ajustement. Les montants sont des variations annualisées **d’encours visées** ou leurs **plafonds**, pas des achats mesurés.

| Décision | ETF / J-REIT | Périmètre |
|---|---|---|
| [31 juillet 2018](https://www.boj.or.jp/en/mopo/mpmdeci/state_2018/k180731a.htm) | Rythme indicatif flexible : 6 000 / 90 Md¥ | Réallocation vers TOPIX. Pour l’enveloppe de 5 700 Md¥ détaillée dans [l’annexe](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2018/rel180731h.pdf), part strictement dédiée à TOPIX de 47,4 % à 73,7 %, effective le 6 août. Le reste peut inclure TOPIX et les deux autres indices ; ce n’est pas sa part réelle. |
| [16 mars 2020](https://www.boj.or.jp/en/mopo/mpmdeci/state_2020/k200316b.htm) | Plafonds temporaires : 12 000 / 180 Md¥ | Accélération possible, mais les rythmes de principe 6 000 / 90 restent rappelés en note. |
| [19 mars 2021](https://www.boj.or.jp/en/mopo/mpmdeci/state_2021/k210319a.htm) | Mêmes plafonds : 12 000 / 180 Md¥ | Achats selon le besoin sans reconduire les anciens rythmes de principe dans la décision ; ETF désormais uniquement TOPIX. |

Un token montant seul coderait le même état en mars 2020 et mars 2021 malgré une différence de mandat. Conserver des champs distincts pour plafond, rythme indicatif, composition et date d’application quand elle est attestée. Ni plafonds ni montants cibles ne sont des achats effectifs.

**Horloge** : dates locales officielles, 0/3 premières minutes de publication vérifiées. En 2021 le [compte rendu](https://www.boj.or.jp/en/mopo/mpmsche_minu/minu_2021/g210319.htm) prévoit une publication immédiatement après la réunion ; l’heure de fin n’est pas une preuve indépendante de mise en ligne. En 2018/2020, les heures imprimées des résumés ou des minutes concernent d’autres publications. En l’absence d’heure documentée, minuit Tokyo suivant puis première frontière H1 strictement plus tard : **16 h UTC de chacune des dates**. Pas de preuve de premier reçu ni de séance ouverte. [Métriques](metrics.json), deux calculs identiques : `node research/token_grammar/asiapolicyetf_h1.mjs`. Trois décisions insuffisantes pour apprendre, réserve fermée.
