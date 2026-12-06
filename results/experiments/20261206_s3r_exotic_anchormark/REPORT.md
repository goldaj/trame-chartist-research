# H1-120 · ANCHORMARK : le prix de départ explique la sensibilité de CUT
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/caedff3d6bca1c223409c2c3fb62ae2d48f1be5c/research/s3r_exotic/PROTOCOL_120_ANCHORMARK.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/anchormark.py). 43800 / 43800 origines de 2017–21 valides aux quatre cellules. Mêmes deux modèles figés, mêmes décisions aux mêmes seuils, aucun nouvel entraînement.

| Marque au départ / à l’arrivée | Signes différents du canonique | CUT complet | CUT à −5 min | Écart complet − censuré |
|---|---:|---:|---:|---:|
| clôture / clôture | 0 | 55,71 % | 54,34 % | 1,37 pt |
| clôture / médiane | 1999 | 55,68 % | 54,29 % | 1,39 pt |
| médiane / clôture | 2273 | 52,72 % | 54,34 % | -1,62 pt |
| médiane / médiane | 3376 | 52,54 % | 54,18 % | -1,63 pt |

**Changer seulement le prix de départ inverse le classement** : l'écart passe de +1,37 à −1,62 point. La baisse de l'avantage du CUT complet est de **2,99 points**, IC apparié corrigé 97,5 % **−3,29 à −2,70 points**. Changer seulement l'arrivée laisse l'écart pratiquement identique (+0,01 point d'effet, IC corrigé −0,20 à +0,23 point). Avec les deux marques lissées, le résultat ressemble à la cellule où l'on ne lisse que le départ. La cible canonique reste inchangée et score toujours 55,71 % pour CUT. Ce diagnostic ne montre pas que l'intégralité du signal est artificielle ni que le modèle à −5 min est meilleur sur l'objectif convenu.

La médiane des cinq clôtures M1 n'est pas le milieu du carnet. L'asymétrie mesurée suggère une dépendance à la transaction de départ, mais ces données ne permettent ni d'identifier un rebond bid–ask ni de conclure à une rentabilité. Pour préciser le mécanisme, le prochain test doit dissocier une capacité à prédire une excursion courte d'une capacité à prédire un déplacement soutenu, sans changer l'objectif primaire.

CPU NumPy 2.3.5, empreintes H1/M1 et sorties source 54/115. Fenêtres jointes aux timestamps exacts, contrôles du canonique et du futur. Deux exécutions donnent les mêmes agrégats. Rejouer CUT-54 et CENSOR-115, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.anchormark --manifest input-manifest.json --out exotic120`. Aucune réserve ni valeur par date publiée.
