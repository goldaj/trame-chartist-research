# D1-699 · REFLECTMIX

Refléter les motifs d'entraînement et inverser leur résidu impose une symétrie au décodeur, sans faire d'un reflet un nouveau jour. Avec égalité de poids, les champs pairs (activité, accord des deux voix) reçoivent un coefficient de taille au plus 5,2·10⁻¹⁷ : la contrainte fonctionne. La copie exacte sans reflet reproduit les décisions du Ridge naturel (écart max de probabilité 8,9·10⁻¹⁶). La symétrie n'améliore pas la direction dans cet essai.

| Décodeur | Exactitude équilibrée sur 1 826 jours | Corrections / dégradations |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Ridge naturel | 52,376 % | 149 / 191 |
| Duplication à poids total fixe | 52,376 % | 149 / 191 |
| Miroir de poids 1/3 | 52,597 % | 124 / 158 |
| Miroir de poids égal | 51,750 % | 116 / 163 |
| Miroir sans inversion du résidu | 52,673 % | 111 / 145 |

Le miroir de poids égal change 231 décisions face au Ridge naturel, mais fait −0,626 point (IC mensuel [−2,154 ; +0,918]). Contre TWIN, −2,771 points [−4,674 ; −0,926]. Brier du candidat 0,247972 contre 0,247736 TWIN. La version partielle ne sauve pas l'hypothèse ; la symétrie retire de vrais degrés de liberté, sans prouver que le marché respecte cette symétrie.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/reflectmix_d1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (0,56 et 0,54 s), toutes les 1 826 origines évaluées, 1 706 ajustées. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.reflectmix_d1 daily699/a`, puis `b`. Prédictions individuelles privées, réserve fermée.
