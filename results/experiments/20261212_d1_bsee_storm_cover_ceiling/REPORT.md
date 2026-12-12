# J+1 : les bulletins de tempête plafonnent sous 57,46 %

[Protocole](PROTOCOL.md) · [Code](check.py) · [Index BSEE](https://www.bsee.gov/resources-tools/planning-preparedness/hurricane/hurricane-history). L’index 2017–21 contient **129 entrées**, mais **125 jours distincts** et **13 tempêtes**. Les quatre entrées répétées proviennent des bulletins communs Marco/Laura. Le masque accepte toutes les entrées, même celles dont le contenu ne serait pas exploitable : c’est généreux pour le calcul de plafond.

| Fenêtre de correction | Origines sur 1 826 | Erreurs TWIN couvertes | Plafond |
|---|---:|---:|---:|
| Lendemain 06 h UTC, 24 h | 125 | 48 | 57,114 % |
| Lendemain 06 h UTC, 48 h | 138 | 54 | 57,445 % |
| Même jour 18 h UTC, 24 h indicatif | 125 | 51 | 57,292 % |
| Même jour 18 h UTC, 48 h indicatif | 138 | 54 | 57,453 % |

Le repère reste **54,521 %**. Même une correction parfaite de chaque erreur couverte ne permettrait pas 60 % pour ce volet seul dans ces fenêtres. Le résultat ne mesure aucune capacité prédictive et n’exclut pas un rôle marginal dans un modèle énergétique plus riche. Le calendrier 18 h est une sensibilité, pas une heure de publication vérifiée. Le [contrôle de source](../20261212_world_bsee_gulf_shutin_clock/REPORT.md) documente la différence entre heure de mesure et de publication, et pourquoi pétrole et gaz restent séparés.

Les 1 826 directions TWIN ont été confrontées aux vraies clôtures des jours UTC reconstruits en H1. Test de délai et d’expiration réussi, pas de fit. `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` ; 0,58 s et aucune réserve ouverte.