# VALID · Les tranches UTC n’autorisent aucune bascule de CENSOR

[Protocole](PROTOCOL.md) · [Garde des six heures](CLOCK.md) · [Code](check.py) · [Agrégats](metrics.json). Découper par quatre tranches fixes de six heures UTC et sens de CUT fournit **8 cellules estimables**. En ajoutant la fréquence des désaccords sur les six heures strictement antérieures, **16**. Aucune cellule n’atteint le seuil TRAIN pondéré de 55 % qui déclencherait une bascule.

| Cohorte, année de clôture de la cible | CUT | Tranche UTC | Tranche UTC + récence |
|---|---:|---:|---:|
| 2020, 8 760 heures | 56,830 % | 56,830 % | 56,830 % |
| 2021, 8 760 heures | 53,807 % | 53,807 % | 53,807 % |

Douze origines de l’historique complet n’ont pas les six prédécesseurs contigus requis ; pour la récence elles reviennent à CUT, sans imputation. Aucun changement de prévision, donc les deux placebos sont structurellement identiques au repère. Ce test n'établit pas l’absence d’un effet calendrier ; il exclut **cette règle figée de bascule** et ne resserre pas le plafond oracle. Ne pas rapprocher le seuil de 50 % après coup pour générer des activations.

Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py CUT_NPZ CENSOR_NPZ`. Hashes, alignements et réserve vérifiés. Aucune donnée individuelle publiée.
