# D1 · Le certificat conjoint réduit plus fortement les frontières disponibles

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Une frontière est « certaine » si toutes les combinaisons discrètes de perturbations du log-milieu gardent la même première frontière et le même signe. Cas nominaux : 22 en 2020 et 28 en 2021.

| Amplitude | Certaines, une coordonnée 2020 / 2021 | Certaines, toutes ensemble | Apparitions possibles manquées par le test simple |
|---|---:|---:|---:|
| 1 pb | 19 / 27 | 17 / 24 | 2 / 0 |
| 5 pb | 14 / 22 | 11 / 17 | 18 / 5 |
| 10 pb | 11 / 17 | 2 / 7 | 37 / 21 |

À 10 pb, **9 frontières sur les 50 nominales** conservent leur position et leur signe dans tout le produit de perturbations, contre 28 dans l’audit isolé. À 1 pb, 41 restent certaines au lieu de 46. Un cas en 2021 à 5 pb émet nécessairement mais sa première frontière ou son signe n’est pas unique ; ce n’est donc pas un token certain. Les verdicts du parseur sont vérifiés par énumération sur les fixtures et par inclusion du témoin simple sur tout le panel. Pas de score de prévision, pas de labels chargés. On ne connaît pas la distribution réelle d’erreur du milieu : il faut une mesure indépendante pour choisir une marge, pas une optimisation du score.

Précontrôle UTC local exécuté. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. TWIN ne sert qu’à épingler les dates.
