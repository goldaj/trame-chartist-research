# H+1 · Les annulations entrelacées ne battent pas CUT

[Protocole](PROTOCOL.md) · [Amendement de source avant calcul](AMENDMENT.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | Heures | CUT | Croisement strict | Corrections / dégradations | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|---:|
| 2017–19 | 2020 | 8 760 | 56,819 % | 56,729 % | 7 / 15 | −0,169 pt |
| 2017–19 | 2021 | 8 759 | 53,813 % | 53,733 % | 9 / 16 | −0,149 pt |
| 2020 | 2021 | 8 759 | 53,813 % | 53,756 % | 9 / 14 | −0,138 pt |

Le fit long émet 2 175 puis 2 398 tokens sur support complet, mais ne change que 22 puis 25 décisions. Le contraste change 1 525/1 639 lettres par rapport au signe brut aux mêmes fronts. Le témoin à classes tournées déplace 2 523 puis 2 853 fronts et fait au moins aussi bien que CUT (56,853 % puis 53,813 %, sans borne basse positive). L’emboîtement et la clôture sans contrainte n’améliorent pas CUT non plus. Le découpage est différent en marché mais ce signal ne transfère pas ; pas de retouche du seuil sur ce lot. Rotation calculable seulement après clôture de la fenêtre complète, témoin et non règle de token en direct.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (cinq entrées 2017–21 et CUT hachés). Aucune cible 2022–26 lue. Aucun prix ni prévision unitaire publié.