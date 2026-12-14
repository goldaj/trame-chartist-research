# H+1 · Le cycle ordinal émet sur une heure sur dix, sans gain transféré

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | CUT | Premier cycle | Réparées / ajoutées | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|
| 2017–19 | 2020, 8 760 h | 56,819 % | 56,854 % | 11 / 8 | −0,047 pt |
| 2017–19 | 2021, 8 759 h | 53,813 % | 53,757 % | 12 / 17 | −0,168 pt |
| 2020 | 2021, 8 759 h | 53,813 % | 53,631 % | 6 / 22 | −0,241 pt |

À fit long, **896 / 931** émissions sur **8 754 / 8 744** fenêtres admissibles, contre 568 / 608 en ne lisant que le sac terminal. Le contenu de la dernière lettre à front égal diffère du cycle 315 / 327 fois. Le témoin à front égal fait 56,852 % en 2020 (q05 +0,011) mais 53,803 % en 2021 ; le réordonné bat le cycle en fit récent mais ne bat pas CUT avec une borne positive. La majoration A>B sans exiger cycle fait un peu mieux en point en 2020, puis sous CUT en 2021. Aucun résultat transféré et aucun rapprochement de 60 %.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (empreintes dans le code). Aucun cours ou cas unitaire republié, réserve fermée.