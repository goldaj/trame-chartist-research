# TRAME : grammaire des lignes de visibilité à J+1

**Pas de gain.** Le token encode les segments qui survolent le relief de la journée ou passent sous ses creux. Les graphes sont construits sur 25 clôtures déjà connues à l'origine. Une permutation fixe des variations conserve leur distribution et leur cumul, mais modifie l'ordre des reliefs.

| Prédicteur | Balanced accuracy, 731 jours BTC 2020/21 | Bascules vs TWIN : corrections / erreurs introduites |
|---|---:|---:|
| TWIN | **56,32 %** | 0 / 0 |
| Statique | 55,91 % | 48 / 53 |
| Visibilité réelle + statique | 54,03 % | 72 / 91 |
| Visibilité permutée + statique | 53,11 % | 94 / 117 |

Effet apparié de la visibilité réelle : −2,29 points contre TWIN, intervalle bootstrap hebdomadaire à 95 % [−5,58 ; +1,09], et −1,88 point contre le statique [−4,72 ; +1,14]. Le fait de dépasser le témoin permuté ne démontre ni gain prédictif ni supériorité sur la référence : 2020 est défavorable, 2021 est à égalité en score avec TWIN. Pas de promotion. Modèle ajusté sur 1 092 jours 2017–2019, même étiquette que TWIN (vérifiée aux clôtures), réserve 2022–2026 non ouverte. Aucun résultat de trading.

Reproduire : `OPENBLAS_NUM_THREADS=1 python run.py /chemin/vers/trame-recovery /chemin/vers/daily39/private_predictions.npz` (Python, NumPy, pandas, SciPy, scikit-learn). Archives Bitstamp annuelles 1 minute 2017–2021 dans `input/`. Seules des métriques agrégées sont publiées.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
