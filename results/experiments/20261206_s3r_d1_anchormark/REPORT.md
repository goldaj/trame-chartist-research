# D1-44 · ANCHORMARK-D1 : le prix de départ explique une partie de l'avantage du plein
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/296a888df471f1fbc2596fcddd348a70ad809166/research/s3r_d1/PROTOCOL_44_ANCHORMARK_D1.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/anchormark_d1.py). 1826 / 1826 origines de 2017–21 valides aux quatre cellules. Mêmes deux modèles figés, mêmes décisions aux mêmes seuils, aucun nouvel entraînement.

| Marque au départ / à l’arrivée | Signes différents du canonique | TWIN complet | TWIN à −3 h | Écart complet − censuré |
|---|---:|---:|---:|---:|
| clôture / clôture | 0 | 54,52 % | 51,17 % | 3,35 pt |
| clôture / médiane | 64 | 54,58 % | 51,18 % | 3,41 pt |
| médiane / clôture | 96 | 52,56 % | 51,39 % | 1,16 pt |
| médiane / médiane | 142 | 53,01 % | 51,50 % | 1,50 pt |

**Remplacer seulement le départ réduit l'avantage de 3,35 à 1,16 point**. Effet apparié corrigé −2,18 points, IC 97,5 % **−3,44 à −1,05**. À l'inverse, lisser seulement l'arrivée laisse l'avantage à 3,41 points (effet +0,06 point, IC corrigé −1,01 à +1,17). Avec les deux marques lissées l'écart vaut +1,50 point, sans certitude qu'il soit positif. Au contraire de H1-120, le classement ponctuel ne s'inverse pas quand on lisse le départ. Même asymétrie de mesure, ampleur et précision différentes.

La cible canonique reste inchangée et score 54,52 % pour TWIN, tandis que RELIC reste le meilleur point brut non confirmé à 55,23 %. La médiane de trois clôtures horaires est un substitut diagnostique seulement, pas une mesure du milieu du carnet. Aucun verdict sur la rentabilité. CPU NumPy 2.3.5, empreintes H1, sorties 38/39, tests d'alignement et causalité ; deux exécutions donnent les mêmes agrégats. Rejouer FIRSTPASS-38 et CENSOR-D1-39, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.anchormark_d1 --out daily44`. Aucune réserve ni valeur par date publiée.
