# TRAME J+1 : appariement de trajectoires à tempos différents

**Pas de gain transportable.** L'appariement flexible donne **55,159 %** contre **56,317 %** pour TWIN, **55,787 %** pour l'appariement sans déplacement, **55,235 %** pour la seconde demi-journée permutée et **55,909 %** pour les seules mesures statiques. Écart flexible − TWIN : −1,158 point, IC 95 % apparié [−4,178 ; +2,024].

| Variante | 2020 | 2021 | Réparées / introduites contre TWIN |
|---|---:|---:|---:|
| TWIN | 56,652 % | 55,698 % | — |
| Statiques | 55,849 % | 56,219 % | 48 / 53 |
| Appariement flexible | 52,321 % | 58,131 % | 68 / 78 |
| Appariement sans déplacement | 52,795 % | 58,933 % | 72 / 77 |
| Appariement flexible permuté | 52,709 % | 57,850 % | 65 / 74 |

Une seule année donne un écart favorable, y compris pour le témoin permuté : ne pas retenir un modèle sur le seul 58,93 % de 2021. 731 mêmes jours MONITOR, 1 092 dates TRAIN, labels vérifiés, pas d'ajustement après observation, réserve 2022–26 fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <daily39.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreintes avant calcul : protocole `0fde76abcd663eb2c883cae4459f79aaeeb67f0b9637063658d45ab190189ce1` ; code `e7ed3c3208df515a7c24cc4016b1f8e6455bd625dc04d17c40cc8dddd8c97cc8`.
