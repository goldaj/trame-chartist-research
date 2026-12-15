# BTC J+1 : le premier routeur du résumé normalisé ne bat pas TWIN deux années de suite

Le résumé normalisé et TWIN sont rejoués chronologiquement ; le routeur voit uniquement les marges et le côté TWIN, et apprend sur les désaccords des années déjà closes. Il retrouve trois corrections sur 2020 et huit sur 2021, mais il dégrade aussi huit décisions en 2021. Aucun gain stable ni 60 % sans réponse connue.

| BA BTC/USD lendemain | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Résumé normalisé seul | 59,752 % | 54,320 % |
| Témoin fréquence TRAIN | 56,652 % | 55,698 % |
| Témoin marge la plus grande | 57,922 % | 54,053 % |
| Routeur marge et côté, appris | 57,363 % | 55,698 % |
| Oracle deux choix, avec réponses | 63,195 % | 60,070 % |

Désaccords TRAIN : 92 en 2020 et 126 en 2021, dont 39 et 60 gagnés par le résumé. Sur MONITOR : 36 et 37 désaccords, le résumé en gagne 24 puis 16. L’optimum rétrospectif de ce **menu à deux choix** n’est pas celui de l'atlas (ni celui du menu pertes + résumé). En 2021 il n’a déjà que 0,07 point de marge au seuil ; du côté des solutions testées, grossir un modèle de marge n’ajoute pas en soi d'information pour choisir.

IC appariés vs TWIN pour le routeur [0 ; +1,442] et [−1,700 ; +1,716] point. Aucun test de rentabilité. Minuit et BA du résumé reproduits ; mêmes seuil, données avant 2022, fit historique reconstruit avant chaque millésime. Aucun score individuel publié. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
