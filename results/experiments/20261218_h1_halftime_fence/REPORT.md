# TRAME H+1 : barrières de mi-heure

**Pas de gain directionnel.** Sur les mêmes 17 520 heures de 2020/21, la grammaire des barrières obtient **54,669 %**, contre **55,308 %** pour CUT, **54,835 %** pour les seules mesures statiques et **54,923 %** pour le témoin qui permute la deuxième demi-heure. Écart apparié à CUT : −0,639 point, IC 95 % par blocs journaliers [−1,027 ; −0,254]. Écart au statique : −0,165 point [−0,482 ; +0,184].

| Variante | 2020 | 2021 | Réparées / introduites contre CUT |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | — |
| Statiques | 56,450 % | 53,239 % | 228 / 321 |
| Barrières réelles | 56,132 % | 53,223 % | 496 / 619 |
| Barrières permutées | 56,533 % | 53,328 % | 414 / 493 |

Le témoin conserve les bornes initiales et la distribution du mouvement final, mais détruit sa chronologie. Ici, respecter cette chronologie ne rend pas la correction plus fiable. Les tests de marché plat, de percée simple et d'inversion ont passé ; 26 277 origines TRAIN et accord intégral des labels MONITOR. Aucune promotion, aucun ajustement sur ces dates. Réserve 2022–26 intacte.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <exotic115.npz>` (Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0). [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreintes avant calcul : protocole `9aec761083036d8cde84de49214906f1f13a1f30e60c1bbf363ad28511c92750` ; code `b54d22ba989a5e94a4eaa2e2858bb005e6151570439256d9d273c6df5eb8a7c7`.
