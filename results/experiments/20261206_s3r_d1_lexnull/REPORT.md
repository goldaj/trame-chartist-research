# D1-21 · LEXNULL (synthétique)

**Un score rétrospectif de 70,32 % peut venir d'un vocabulaire riche sans aucun signal.** Ici les symboles et les labels sont indépendants; aucune donnée Bitcoin n’a été lue. Deux échantillons indépendants de 1 826 observations chacun, classes équilibrées, 1 000 réplications par taille.

| Symboles | Score rétrospectif attendu | Score rétrospectif simulé | Test indépendant, fréquence entraînée |
|---:|---:|---:|---:|
| 4 | 51,62 % | 51,61 % | 50,07 % |
| 32 | 55,19 % | 55,18 % | 50,01 % |
| 128 | 60,43 % | 60,46 % | 50,06 % |
| 512 | 70,32 % | 70,27 % | 50,00 % |
| 1 826 | 83,68 % | 83,66 % | 50,01 % |

Le chiffre rétrospectif est invalidé volontairement : il attribue à chaque symbole la classe majoritaire **des mêmes observations évaluées**. À 512 symboles, 97,18 % des observations de test ont pourtant un symbole déjà rencontré dans TRAIN. Environ 58,47 % des observations de test relèvent d’un symbole vu seulement deux à quatre fois. Le simple taux de couverture ne contrôle donc pas la mémorisation. L'apprentissage par fréquence avec repli lissé vers un symbole parent a aussi une BA de 49,99 %, tout en abaissant le Brier de 0,33965 à 0,25639 à 512 symboles. La constante idéale du monde nul a un Brier de 0,25.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_21_LEXNULL.md) : `abed673f1d3ea9b20f6df96ec8452354ae0336ed`. Expectation rétrospective calculée exactement via une CDF binomiale, approximations simulées dans la marge préinscrite de 0,15 point. Les décodeurs prospectifs restent tous dans [49,5 %, 50,5 %] en moyenne. Deux exécutions CPU monothread : mêmes JSON octet pour octet. [Agrégats et empreintes](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.lexnull --out daily21`. Aucun lien entre ce 70 % et la prévisibilité du BTC.

**Suite** : sur le panel D1 existant uniquement, comparer les raffinements d’un vocabulaire emboîté sur trois champs connus, avec quantiles TRAIN, fréquence lissée et repère TWIN. Publier l’occupation réelle de chaque niveau et conserver toutes les origines.
