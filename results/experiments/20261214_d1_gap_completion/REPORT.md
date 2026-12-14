# J+1 · Remplir les niveaux sautés n’apporte pas de gain transférable

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | TWIN | Remplissage strict | Réparées / ajoutées | Quantile 5 % du delta |
|---|---|---:|---:|---:|---:|
| 2017–19 | 2020, 366 j | 56,696 % | 57,523 % | 12 / 10 | −0,709 pt |
| 2017–19 | 2021, 364 j | 55,838 % | 55,838 % | 5 / 5 | −1,393 pts |
| 2020 | 2021, 364 j | 55,838 % | 56,400 % | 9 / 7 | −0,836 pt |

À fit long, **344 → 357** activations, mais **77 → 41** fermetures (22,38 % → 11,48 %). Le signe final et le saut initial diffèrent 59 / 30 fois aux mêmes fronts. Le témoin même front basé sur le saut initial fait 56,364 % en 2021 fit long (q05 −0,843) mais 53,945 % fit récent ; les autres frontières ne battent pas TWIN. Le Brier strict s'améliore légèrement aux trois comparaisons, sans borne directionnelle positive. La dérive du taux de complétion apparaît aux deux horizons ; la prochaine expérience doit tester une normalisation causale avant de retoucher le modèle. Aucun seuil validé, réserve fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 TWIN_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée.