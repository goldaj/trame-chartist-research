# J+1 · Réduire la parité évite une partie de la baisse, sans gain sur TWIN

| Part de parité | TRAIN 87 jours | TRAIN 146 jours |
|---:|---:|---:|
| 0 % | 55,192 % | 56,078 % |
| 25 % | 55,630 % | 56,095 % |
| 50 % | 55,296 % | 53,076 % |
| 75 % | 55,998 % | 52,953 % |
| 100 % | 55,436 % | 51,619 % |

Sur les **mêmes 365 jours de 2020**, TWIN donne **56,832 %**. Les extrêmes reproduisent exactement l’expérience parité seule/iid. Aucun des six nouveaux résultats ne dépasse TWIN ; 25 % de parité sur TRAIN long ne fait que +0,017 point vs iid (42 réparations, 44 nuisances vs TWIN ; pondération par classe). L’écart qui sépare la meilleure pondération observée sur les deux fenêtres (75 % vs 25 %) est un diagnostic d’instabilité, pas un critère de sélection validé. La borne inférieure unilatérale à 95 % est négative pour tous les bras.

Rejouer `python run.py RACINE_ARTEFACTS DOSSIER_ZIP_Q4 DOSSIER_REST`. Empreintes et métriques complètes dans `results.json` ; UTC, mêmes contrôles sur le masque commun, aucun seuil ajusté sur 2020 et réserve fermée.
