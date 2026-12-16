# J+1 — Le double franchissement de parité ne dépasse pas le témoin sur deux ans

| Précision directionnelle équilibrée | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Pression non filtrée | 60,260 % | 51,417 % |
| Pression avec support admissible uniquement | 60,971 % | 51,430 % |
| Deux côtés de la parité, ±5 pb | 57,554 % | 55,965 % |
| Même règle sur la veille | 56,415 % | 55,965 % |
| Étendue ≥10 pb sans position de la parité | 61,787 % | 54,533 % |

Le filtre nominal a six réparations et quatre nouvelles erreurs sur 35 jours actifs en 2020, puis une réparation et aucun dégât sur 14 jours en 2021. Le témoin d'une journée plus ancienne fait exactement le même score de direction sur 2021. Le témoin d’étendue et le témoin de support franchissent 60 % **uniquement sur le lot 2020 déjà connu** et retombent sous TWIN en 2021 ; le Brier du témoin d’étendue se dégrade alors aussi. Ces contrôles négatifs sont figés, non promus. Aucun nouveau candidat ne passe 60 %.

Support : 346/353 dates à deux fenêtres couvrant chacune 24 heures de clôtures strictement passées, sans inventer les trous. L’admissibilité est identique dans tous les bras externes ; les nombres d'activations diffèrent (étendue 203/81, retard 37/14). Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`, précontrôle D1 réussi, empreintes via `research/s3r_exotic/pegstress_h1_238.py`, SHA-256 `25f6477c1834bc8c92935cfd78f80aa8c058945f44862a61cfe5ecd31ed2f0a4`. Clé `inversion` héritée pour le double franchissement. Aucun accès à la réserve.
