# H+1 — Sept jours de CFNAI ne suffisent pas, même avec correction parfaite

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

CUT gelé : **55,714 % sur 43 800 origines**. Ces plafonds supposent que toutes les erreurs exposées sont réparées sans aucun dommage ; ce ne sont pas des scores de prévision. Ils valent pour 21 éditions vérifiées, pas pour l’historique CFNAI complet.

| Activation après disponibilité | Heures uniques | Erreurs accessibles | Plafond sur toute la cohorte | Plafond hors éditions 2020 |
|---|---:|---:|---:|---:|
| 6 h | 126 | 64 | 55,860 % | 55,821 % |
| 24 h | 504 | 245 | 56,272 % | 56,131 % |
| 7 j | 3 504 | 1 597 | 59,357 % | 58,540 % |
| 30 j | 14 568 | 6 462 | 70,452 % | 67,151 % |

« Hors éditions 2020 » conserve le dénominateur de 43 800 heures, mais interdit les corrections liées aux cinq publications de 2020.

Sur 30 jours, **environ 29,1 % du gain idéal** suffirait en l’absence de dommage ; cela ne dit pas comment identifier ces erreurs et ne transforme pas 21 publications en 14 568 observations macro indépendantes. Les 528 heures comptées deux fois ont été retirées. Une piste d’état lent reste arithmétiquement possible mais doit battre, à mêmes dates, un témoin qui sait seulement quand le chiffre a paru et depuis combien de temps. Au [test J+1 de la famille](../20261213_d1_cfnai_21_editions_sign/REPORT.md), le signe publié sur sept jours ne bat ni TWIN ni le témoin périmé apparié. Pas d’ajustement, deux lectures identiques et réserve fermée. Rejouer : `python run.py ARCHIVE_LOCALE_CUT`.
