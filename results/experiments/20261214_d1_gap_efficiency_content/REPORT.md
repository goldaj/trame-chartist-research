# J+1 · Aucun avantage transféré de l’efficacité du trajet à fronts identiques

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit et test | TWIN | Signe terminal seul | Signe × efficacité | Quantile bas du delta efficacité vs TWIN |
|---|---:|---:|---:|---:|
| Long, 2020 (366 j) | 56,696 % | 57,523 % | 56,579 % | −2,487 pts |
| Long, 2021 (364 j) | 55,838 % | 56,107 % | 56,376 % | −0,837 pt |
| Récent, 2021 (364 j) | 55,838 % | 56,412 % | 56,388 % | −0,524 pt |

À fit long, **77 / 41 fronts identiques**, dont 21 / 13 contenus modifiés par l’efficacité. Le candidat fait 13/15 réparations/dégradations en 2020 et 8/6 en 2021. Le témoin sans demi-tour atteint 56,938 % sur 2021 (8/4 ; borne −0,272 pt), mais ne transfère ni en 2020 ni au fit récent. Le signe simple reste marginalement meilleur en point au fit récent. Les différences de contenu ne justifient pas de retoucher cette famille après observation. Aucun accès réserve, aucun 60 % atteint.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 TWIN_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée.