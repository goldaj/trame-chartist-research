# D1-22 · LEXICON

**51,06 % pour le vocabulaire fin, contre 54,52 % pour TWIN additif.** Le lissage et le repli permettent de tester tous les mots, mais les fréquences de trois champs discrétisés ne produisent pas de meilleur signal directionnel. Même 1 826 clôtures cibles 2017–21, cinq plis annuels, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Additif TWIN | 54,52 % | 0,247736 |
| Ridge sur les trois champs non discrétisés | 52,40 % | 0,248232 |
| Fréquence lissée, 8 mots | 51,35 % | 0,248797 |
| Fréquence lissée, 64 mots | 50,37 % | 0,253587 |
| Fréquence lissée, 512 mots | 51,06 % | 0,256286 |
| 512 mots, labels TRAIN retardés | 51,95 % | 0,257031 |

512 – additif : −3,47 points, IC mensuel apparié 95 % −6,38 à −0,60 point (1/5 années). 512 – 8 : −0,29 point (−2,87 à +2,47; 3/5). 512 – témoin retardé : −0,90 point (−4,03 à +2,47; 2/5). Aucun des critères conjoints ne passe. Le renvoi aux parents ne rend pas les mots précis ni fiables pour ce mécanisme.

Au niveau 512, entre **271 et 280 mots** sont observés par pli dans TRAIN. Sur SCORE, 9 observations retombent sur un mot inédit, 23 sur un singleton TRAIN, 162 sur un mot observé deux à quatre fois et 1 632 sur au moins cinq occurrences. Ces fréquences sont un diagnostic : aucune origine n’est exclue.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_22_LEXICON.md) : `cf08db85e2f396ba71e04eafc9e4e0013c517f3c`. Le premier lancement s’est arrêté avant le calcul de marché sur une valeur attendue erronée d’une fixture (deux seuils nuls, pas trois). Après correction de cette assertion sans changement du protocole ni de l’encodage, deux runs CPU ont donné exactement les mêmes JSON et NPZ privés. Tests : emboîtement, inédit/repli, contrôle des labels et des entrées futurs, alignement prix-volume. [Agrégats et empreintes](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.lexicon --data input --out daily22`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas rechercher une meilleure taille sur ces scores. Tester si le mot apporte quelque chose au décodeur continu comme correction de ses résidus calculés hors échantillon dans TRAIN, plutôt que de remplacer l'ensemble des champs.
