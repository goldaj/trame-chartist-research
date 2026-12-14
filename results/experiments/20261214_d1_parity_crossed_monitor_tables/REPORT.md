# J+1 · La vraie parité bat le croisement en 2021, mais pas en 2020

| Entraînement → suivi | TWIN | Sans parité | Parité réelle | Tables croisées seulement au suivi |
|---|---:|---:|---:|---:|
| Q4 2019 (87 j) → 2020 (365 j) | 56,832 % | 55,192 % | **55,436 %** | **57,920 %** |
| 2019 étendu (146 j) → exactement les mêmes jours 2020 | 56,832 % | 56,078 % | **51,619 %** | **54,901 %** |
| 2020 (355 j) → 2021 (364 j) | 55,838 % | 57,379 % | **59,357 %** | **56,877 %** |

Échanger les deux groupes simultanément est une **identité exacte**, scores et directions. Le croisement ne change ici que le lien des tables déjà apprises vers les mêmes 24 observations. La parité réelle gagne **+2,480 points** sur ce témoin en 2021 (43 réparations, 34 nuisances), mais borne unilatérale **−0,826 point** ; sur 2020 elle lui cède 2,484 ou 3,282 points. L’effet 2021 face à TWIN est positif dans le bootstrap exploratoire (borne +0,487 point), mais ni stable entre fenêtres ni ≥60%. Les 357 jours couverts dans chaque année ne sont pas les mêmes calendriers et 2020 n’est pas indépendant dans la chaîne qui le réemploie pour entraîner. Aucune variante retenue ni reserve ouverte.

Rejouer `python early.py RACINE_ARTEFACTS DOSSIER_ZIP_Q4 DOSSIER_REST` et `python later.py RACINE_ARTEFACTS ZIP_ETH_JUILLET_2021`. Les sources REST ajoutées sont qualifiées pour le signe uniquement, pas pour les volumes, et les trous ne sont pas comblés.
