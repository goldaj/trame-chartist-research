# H1-107 · LATTICECHECK : l'ordre multi-échelles ne bat pas CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/782c056855309c7512329fb5e926be27a70951db/research/s3r_exotic/PROTOCOL_107_LATTICECHECK.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/latticecheck.py). 43 800 origines de 2017–21 ; bras riche LATTICE et CUT reproduits bit à bit.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| check | 55.7290 % | 0.2455535 |
| constant | 50.0000 % | 0.2498756 |
| cut | 55.7143 % | 0.2456420 |
| hour | 55.0115 % | 0.2469129 |
| reverse | 55.5864 % | 0.2455659 |
| sorted | 55.6400 % | 0.2455852 |
| whole | 55.5427 % | 0.2455992 |

**55,7290 % contre 55,7143 %** pour CUT (+0,015 point ; IC apparié mensuel 95 % −0,143 à +0,175 point, seulement deux années gagnantes). La variante nativement ordonnée gagne cinq années sur cinq face à l'ordre inversé, avec borne corrigée très légèrement positive (+0,007 point). Mais le tri par efficacité rend l'écart non attribuable (IC −0,039 à +0,215 point) et CUT n'est pas dépassé de façon robuste. Le gain brut détecté au cycle précédent n'est pas retenu.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de LATTICE plus contrôle que témoins gardent les mêmes blocs et le terminal. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Rejouer LATTICE-106 d'abord puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.latticecheck --manifest input-manifest.json --out exotic107`. Aucune réserve ni valeur par cas publiée.
