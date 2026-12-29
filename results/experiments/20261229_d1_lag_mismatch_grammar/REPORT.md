# Grammaire des désaccords multi-lags : complexité sans transport

Préenregistration `bd4c5044e3e6e5d2b732825449ef5134aeb50a8a`. FNV vérifiée, 65 536 mots exhaustifs, 116 préfixes, deux replays identiques 6 350/6 277 ms. 12/12 BA parent reprises (tolérance 1e−12), 60 nouvelles, 72 évaluations. D(1/2/3) survit au renversement du mot complet par bijection des paires ; D(k) ≤ k D(1) par chaîne de k transitions adjacentes, et parité D2 déterminée par les quatre signes extrêmes des deux chaînes de parité. Les fixtures vérifient ces identités, 614 triplets réalisables avant ajout du dernier signe, 1 228 codes joint au lieu de 6 720 nominaux. Support LAG12 = 228/480 ; les deux témoins ordre ROT et REVERSE ont également 228 codes réalisables. Contrôle BAG réduit à huit codes seulement, pas une ablation à capacité identique. Les écarts de support doivent rester dans l'interprétation.

| Fenêtre | LAST | COUNT8 | LAG1 | LAG2 | LAG3 | LAG12 | LAG123 | LAG12-ROT | LAG12-REVERSE | LAG12-BAG | LOCAL23 | LAG12-OLDER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 52.019 | 45.701 | 52.252 | 50.837 | 50.304 | 48.777 | 50.789 | 44.059 | 46.140 | 52.616 |
| 2016 | 46.932 | 54.954 | 51.703 | 49.057 | 50.330 | 51.026 | 48.736 | 53.205 | 50.806 | 46.932 | 46.868 | 49.441 |
| 2017 | 53.403 | 49.180 | 50.177 | 50.942 | 51.695 | 52.681 | 49.684 | 49.424 | 52.925 | 50.000 | 46.706 | 48.426 |
| 2018 | 55.632 | 51.347 | 48.817 | 47.737 | 49.829 | 48.838 | 49.381 | 46.704 | 48.848 | 55.632 | 56.892 | 50.635 |
| 2019 | 48.995 | 50.239 | 52.451 | 46.732 | 50.723 | 51.785 | 48.129 | 52.783 | 53.300 | 48.995 | 47.349 | 49.908 |
| 2020–21 | 57.362 | 52.992 | 55.269 | 50.115 | 50.899 | 51.065 | 52.662 | 51.969 | 50.930 | 57.362 | 55.269 | 53.593 |

## Dernière fenêtre, 731 jours

| Bras | Réparations / dommages vs LAST | Borne vs LAST pp | vs COUNT | vs LAG1 | vs ROT |
|---|---:|---:|---:|---:|---:|
| LAST | 0/0 | 0.000 | 1.056 | -1.414 | 1.301 |
| COUNT8 | 99/133 | -7.871 | 0.000 | -5.924 | -2.621 |
| LAG1 | 130/149 | -6.016 | -1.033 | 0.000 | -0.186 |
| LAG2 | 162/215 | -11.472 | -5.795 | -8.908 | -5.225 |
| LAG3 | 168/213 | -10.405 | -5.899 | -8.391 | -5.152 |
| LAG12 | 133/180 | -10.247 | -5.237 | -7.716 | -4.660 |
| LAG123 | 163/201 | -9.028 | -3.274 | -6.400 | -3.562 |
| LAG12-ROT | 139/179 | -9.661 | -4.426 | -6.854 | 0.000 |
| LAG12-REVERSE | 168/211 | -11.512 | -5.896 | -9.147 | -4.854 |
| LAG12-BAG | 0/0 | 0.000 | 1.056 | -1.414 | 1.301 |
| LOCAL23 | 119/138 | -5.458 | -0.833 | -3.639 | -0.547 |
| LAG12-OLDER | 153/183 | -8.358 | -2.849 | -5.218 | -2.502 |

RECENT : LAG12 51,065 % contre 57,362 % LAST (133R180D, borne −10,247 pp), rotation 51,969. LAG123 52,662 et 110/731 origines portant une signature jamais vue TRAIN (LAG12 20, ROT 14). Le code LAG12 diffère de ROT 623/731, de REVERSE 540/731, pas autant de différences de prévisions. LAG1 et LOCAL23 ont même BA55,269 par coincidence d'agrégat mais réparations/dommages différents (130/149 vs119/138). BAG exactement LAST dans cinq fenêtres, pas 2017 (BA50,000 % contre53,403). Ce n'est pas un témoin capacité apparié. 2015 LAG3 borne positive vs LAST mais négative vs COUNT ; 2018 LOCAL23 56,892 % contre55,632, borne −1,608 pp. Aucun avantage transporté. Le code plus riche LAG123 n'a pas de témoin d'ordre de dimension identique, n'isole pas causalement l'effet d'un lag supplémentaire. Aucun gain robuste ni promotion, réserve fermée, TWIN non apparié descriptif. Ne pas retuner les lags après lecture.

Rejouer `node run.js <CSV strictement borné aux lignes 1–3654>`, agrégats seulement.
