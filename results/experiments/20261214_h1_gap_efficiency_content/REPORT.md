# H+1 · Le trajet distinct ne corrige pas mieux à frontière égale

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit et test | CUT | Signe terminal seul | Signe pondéré par l’efficacité | q05 de son delta vs CUT |
|---|---:|---:|---:|---:|
| Long, 2020 (8 760 h) | 56,819 % | 56,704 % | 56,741 % | −0,238 pt |
| Long, 2021 (8 759 h) | 53,813 % | 53,733 % | 53,745 % | −0,126 pt |
| Récent, 2021 (8 759 h) | 53,813 % | 53,825 % | 53,803 % | −0,068 pt |

Le ratio change réellement 527 / 338 contenus sur **1 583 / 978 fronts** en 2020/21 (fit long), mais ne corrige que 19/9 décisions et en dégrade 26/15. Tous les bras émettent aux mêmes fronts ; les demi-tours et le trajet sans demi-tour n'améliorent pas CUT. Le témoin sans demi-tour encode zéro pour les autres trajets tout en conservant le masque d’émission. Le Brier varie très peu et ne change pas la conclusion sur la direction. Le contrôle [synthétique](../20261214_gram_gap_efficiency_content/REPORT.md) prouvait un contenu distinct, non un signal prédictif. Réserve fermée, pas de seuil retouché.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP_M1 CUT_pre2022.npz` (empreintes dans le code). Aucun cours ni prévision unitaire publiée.