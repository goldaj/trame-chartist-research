# D1-1203 · Densités conditionnelles sur token horaire fixe

Sur les **1 826 jours** : TWIN **54,521 %**, 4 composantes TRAIN long **50,097 %**, 1 composante long **52,937 %**, Ridge long **52,538 %**. Delta primaire **−4,424 points**, IC95 % mensuel apparié **[−6,844 ; −2,033]**. Le modèle primaire change 532 décisions, pas d’avantage de capacité. TRAIN long 1 436 origines ; court 706. Tous les ajustements convergent. La provenance du volume et le token restent inchangés.

Le précontrôle de minuit rejette les heures manquantes et vérifie l'absence de futur ; dans le code testé, la grille se construit en arrière depuis t−2d. Deux relectures identiques via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_conditional_density_d1_1203.py SORTIE`. Réserve fermée, protocole fixé et pas de nouvelle grammaire.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).