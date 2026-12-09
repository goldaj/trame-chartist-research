# D1-703 · MARGINORTHOGONAL

Retirer aux vingt champs ce qu'ils reproduisent déjà de la confiance de TWIN change **101 directions** contre les mêmes champs bruts. La projection retire 3,61 % de leur variance en moyenne sur les données d'apprentissage, mais la variance remonte à 100,54 % dans le mois suivant ; la décomposition apprise ne se transporte pas mécaniquement. Les produits scalaires résiduels en apprentissage restent sous 1,9·10⁻¹⁴. Ces faits ne prouvent pas l'indépendance statistique du résidu.

| Variante | Exactitude équilibrée sur 1 826 jours | Corrections / dégradations |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Confiance seule | 54,571 % | 1 / 0 |
| Champs bruts, avec ou sans confiance | 52,376 % | 149 / 191 |
| Champs orthogonalisés, avec ou sans confiance | 51,792 % | 163 / 212 |

Écart du candidat −2,729 points à TWIN (IC mensuel [−5,389 ; −0,223]), Brier 0,248435 contre 0,247736. Ajouter la confiance aux champs bruts comme aux champs orthogonalisés ne modifie aucune décision de sa paire. La confiance seule ne change qu'une décision, ne constitue pas un progrès établi, et ne suffit pas à expliquer les écarts. Retirer cette composante ne sauve pas la grammaire.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/marginorthogonal_d1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (0,58 et 0,52 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.marginorthogonal_d1 daily703/a`, puis `b`. Prédictions individuelles privées, réserve fermée.
