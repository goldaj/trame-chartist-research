# D1 · Le motif est souvent connu tôt, sans amélioration directionnelle

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Deux motifs H2 à distance d’édition, avec frontière certaine pour tous les suffixes U/D/plat. Seuil de plat et ajustements sur 1 092 origines TRAIN.

| BA | 2020 (366 jours) | 2021 (364 jours) |
|---|---:|---:|
| TWIN local | 56,696 % | 55,838 % |
| Motif final | 56,696 % | 56,107 % |
| Motif certain au pas 7 | 56,371 % | 55,301 % |
| Âge du certificat | 51,651 % | 53,102 % |
| Somme signée U/D | 55,957 % | 52,027 % |

- **Structure :** 246/366 et 254/364 fenêtres sont certifiées avant le dernier pas, mais seulement 188 et 181 avec un motif non neutre. B gagne plus souvent qu’A (162 vs 85 en 2020 ; 157 vs 71 en 2021), malgré des motifs à fréquences U/D égales.
- **Prévision :** le motif final ne change aucune direction en 2020 et gagne **une** décision sans dommage en 2021, avec borne basse nulle et Brier légèrement pire. Le précoce entraîne 0/1 puis 1/3 réparations/dommages, et reste sous TWIN. Certifier tôt le découpage n’équivaut pas à prédire plus tôt : TWIN et sa cible sont aux mêmes heures pour tous les bras.
- Garde UTC avant fit, trie de 9 841 préfixes, égalité du verdict certifié et final vérifiée. Aucune réserve ni cas publié. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`.
