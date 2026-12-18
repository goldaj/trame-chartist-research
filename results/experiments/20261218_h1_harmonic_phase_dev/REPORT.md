# BTC H+1 — la phase harmonique ne fait pas mieux que les amplitudes

[Protocole](PROTOCOL.md) enregistré avant l'essai (`b5d1c5b724716c5d52cb5083f1f0fd41c764559c`). 17 517 heures d'ajustement 2017–18, 8 760 heures de développement en 2019, mêmes cibles vérifiées aux clôtures. Aucun score 2020/21 ; réserve 2022–26 fermée.

| Bras | Balanced accuracy | Corrections / erreurs introduites | Borne inf. 95 %, points vs CUT |
|---|---:|---:|---:|
| CUT | 57,282 % | — | — |
| Spectre sans phase | 56,831 % | 360 / 383 | −0,901 |
| Harmoniques à phases réelles | 56,830 % | 376 / 400 | −0,899 |
| Mêmes amplitudes, phases aléatoires | 56,980 % | 372 / 382 | −0,768 |

Sur ce lot, la phase réelle fait **−0,001 point face au socle et −0,149 point face au témoin à phases aléatoires**. Aucun gain ni promotion. Le témoin préserve bien les amplitudes, la composante moyenne et la fréquence de Nyquist ; il n'est pas un modèle à déployer. Les fixtures de signe, de translation et de phase passent. Ce résultat ne s'étend pas à l'ensemble des descripteurs de rythmes possibles.

[Code](run.py), [métriques](metrics.json), deux exécutions identiques octet pour octet. Commande `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine> <trace-CUT-npz>`. SHA-256 code : `07c4a5e2a7d29e83b22052fca30d9e77d21b9f0eea64322cca45732fa7c81a89`, métriques : `0547ba880a29f69a23e6dd47994cbe3efc65815ccaa811f9ee0b45c31b8981cc`. Aucun prix ou score individuel republié.
