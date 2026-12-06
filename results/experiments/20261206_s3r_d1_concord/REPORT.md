# D1-26 · CONCORD : pondérer les continuations horaires par le volume n'aide pas

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/afaf119a7425aa94f87dc17fb59e324b5b8e6a21/research/s3r_d1/PROTOCOL_26_CONCORD.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/concord.py). 1 826 clôtures cibles 2017–21, Ridge identique à TWIN, périodes réservées fermées.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| additive | 54.52 % | 0.24774 |
| compass | 53.52 % | 0.24812 |
| concord | 52.87 % | 0.24796 |
| constant | 50.00 % | 0.24883 |
| daily | 52.29 % | 0.24793 |
| lean | 53.18 % | 0.24795 |
| shift | 54.00 % | 0.24759 |
| uniform | 53.55 % | 0.24783 |

**52,87 % contre 54,52 %** pour TWIN additif (−1,65 point ; IC apparié mensuel 95 % −3,22 à −0,17 point). La pondération alignée est sous les témoins uniforme (53,55 %) et décalé (54,00 %) ; le bras frugal à 53,18 % ne suffit pas. Le meilleur Brier des nouveaux bras appartient à un témoin. La poursuite d'un mouvement avec fort volume dans le jour clos ne fournit donc pas de gain attribuable ici pour la direction D1.

CPU NumPy 2.3.5, source SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures pour alternance, volume nul, changement d'échelle et causalité. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.concord --data input --out daily26`. Aucun prix ou vecteur par date publié.
