# D1-773 · PARETOANTIPHON

Faire répondre un token minute de sens opposé au dernier token 3 minutes, en reprenant le dictionnaire à trois témoins de [TRIPARETO](../20261209_s3r_exotic_tripareto/REPORT.md), ferme sur **225 jours sur 1 826 (12,3 %)**. La direction équilibrée atteint **53,673 %, contre TWIN 54,521 %** (−0,847 point ; IC 95 % par blocs mois [−1,736 ; +0,092], 78 décisions changées). Aucun gain établi.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| M1 répond à M3 de sens opposé | 225 | 53,673 % |
| M1 répond à M3 sans exiger d’opposition | 385 | 53,004 % |
| M1 répond à un autre M1 de sens opposé | 640 | 52,445 % |
| Premier M1, sans réponse exigée | 1 713 | 53,309 % |
| TWIN | — | 54,521 % |

Les 6 662 occurrences M1 et 1 708 M3 ne sont pas un nouveau nombre de cas indépendants. La première fermeture moyenne retarde de 388 à 769 minutes en exigeant le dialogue opposé M1/M3. Cette grammaire donne 54,190 % avec TRAIN 2015–16 (711 journées admissibles), contre 53,673 % avec TRAIN 2013–16 (1 441), donc davantage de recul n'améliore pas ce pilote.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/paretoantiphon_d1_773.py). Deux sorties identiques (agrégats et prédictions privées). La règle ne peut pas employer comme antécédent M3 la demi-heure qu'elle est en train d'encoder en M1. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/paretoantiphon_d1_773.py local_paretoantiphon
```
